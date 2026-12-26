# Symbols and parts: the Parts tab, materials list, finding parts, grouped parts lists

| Task | Section |
|---|---|
| Edit the information of several symbols at once | [1](#1-editing-several-symbols-at-once) |
| Choose how one relay shows its contacts | [2](#2-relay-contact-display) |
| Export a parts list with identical parts added up | [3](#3-grouped-parts-list) |
| Where a symbol is, taken from its folio | [4](#4-the-place-of-a-symbol) |
| Edit a symbol's articles on the Parts tab | [5](#5-the-parts-tab) |
| Keep a unit price and labour time per part, and total them | [6](#6-prices-and-labour-time) |
| Edit, import and export the materials list | [7](#7-the-materials-list-window) |
| Ask a symbol's label and part as it is placed | [8](#8-label-and-part-when-a-symbol-is-placed) |
| Find a part by words and filters | [9](#9-find-part) |
| Count one label in one place as one device | [10](#10-one-label-in-one-place-is-one-device) |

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

A second box, **Add prices and labour time, with project totals**, is available
once the first is ticked. See [section 6](#6-prices-and-labour-time).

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

## 5. The Parts tab

The articles of a symbol (the main article and auxiliary articles 1 to 4) have
their own **Parts** tab in the symbol's properties. The label, plant, location,
function, comment and notes stay on the **Information** tab. Nothing changes in
saved files: the tab shows the same fields as before.

* On the left, a list with two columns, **Article** and **Quantity**. The
  quantity can be edited in the list. Buttons add an article, remove or clear
  the selected one, and **Choose from materials list...** (in the side panel,
  **List...**) picks a part from the materials list.
* On the right, the fields of the selected article, **Article number** before
  **Description**.
* The side panel stays narrow. The standalone dialog opens larger and keeps its
  splitter position.
* **Typing a known article number fills in the rest.** Type or paste an article number that is in the materials list into **Article number**, and the matching article's details are filled in from the list. Only a change to that field triggers it, so your own edits to the other fields are not overwritten while you work. The article numbers and categories of the materials list also appear in the field's suggestions.
* **Choose from materials list...** opens on the article already set: its group is opened, the entry selected and scrolled into view.
* Below the main article's model, a **Device type** field and what the type
  is made of, with the buttons **Set this symbol from the device type...** and
  **Change the device type...**. See [Device types](device_types).

![The Parts tab of a contactor coil: article number, description, manufacturer, order number, the Device type CONTR10 with its line "2 of 5 part(s) drawn" and the buttons Set this symbol from the device type and Change the device type](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/parts-tab.png)

Added in #1835, #1886.

---

## 6. Prices and labour time

A symbol's information has two more fields, **Unit price** and **Labour time [h]**,
beside width, height and depth. Each takes a plain number with up to four
decimals (`0.0045`, `0.125`). They are filled from the materials list like the
dimensions, and can be picked as columns of the parts list export. The price has
no currency. Auxiliary contact blocks have no price or labour time. A project
that never sets them is saved as before.

The same change makes the export fields **Width**, **Height**, **Depth** and
**Cross-reference** work. Picking one used to give *Request refused* on
**Preview**.

![The lower part of the Parts tab, with the fields Unit price (28.5) and Labour time [h] (0.25) under the dimensions](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/parts-tab-prices.png)

In the grouped parts list ([section 3](#3-grouped-parts-list)), the box **Add
prices and labour time, with project totals** adds for each part a unit price, a
total price, a labour time and a total labour column, and a last line, **Total**,
for the whole project.

* Each symbol's price is multiplied by its own quantity. Two symbols with the same
  part number but different prices still total correctly; the unit price cell is
  then left blank.
* A symbol with no price adds nothing and shows an empty cell, not 0.
* The total does not say how many parts lack a price.
* `--export-bom` does not have this option.

Added in #1883, #1902.

---

## 7. The materials list window

The materials list is the CSV file of parts that **Choose from materials list...**
opens (the file is set in the settings). Its window, *Materials list*, has a
tree of parts on the left and the details of the selected part on the right.

### Opening it to manage the list

You do not have to be placing a part to work on the list. Two places open the
same window as a manager:

* **Project → Manage material list...**
* **Manage...** beside the *Materials list file* box in **Settings → Configure
  QElectroTech → General → Collections**.

Both use the file set in the settings, or `qet_material_list.csv` in your
Documents folder when none is set, and create it with its header line if it
does not exist yet. In this manager mode the window has a **Close** button
instead of **Apply** and **Cancel** (nothing is chosen, so there is nothing to
apply), and **double-clicking** a part opens it for editing, where in the
choosing window the same double-click picks the part and closes the window.
Everything else below works the same way.

![The Materials list window opened by Project, Manage material list: parts grouped by category on the left with Contactors open and one part selected, its fields on the right, and a Close button at the bottom right](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/parts-manage-material-list.png)

* **Search:** looks in all columns. **Group:** None, Manufacturer or Category
  (Category by default). **Filter:** a field and a value.
* The details table shows every column. Select several rows and press Ctrl+C,
  or use the context menu, to copy them as text and as an HTML table that pastes
  into a spreadsheet.
* **New** and **Edit** work in the details table. A button per row opens a
  multi-line editor. **Save** and **Cancel** replace **Apply** while editing.
* **Category** is an editable drop-down while you create or edit an entry. It lists every category already in the file, and you can type a new one, which is offered from then on.
* **Duplicate** copies an entry and adds `(1)`, `(2)`... to its article number.
* **Remove** asks first, for one entry or several.
* The right-click menu of the tree has **New**, **Edit**, **Duplicate**, **Remove**
  and **Export...**.
* **Import...** reads a CSV file. When an imported article number exists with
  other values, you choose **Update existing**, **Skip existing** or **Keep both**.
  A message gives the count added, updated and skipped.
* **Export...** saves the selected entries, or **Export Visible** or
  **Export All** when nothing is selected, to CSV.

Editing reloads the file first, so changes you made to other rows in a
spreadsheet in the meantime are kept, and the file is written in one step.

Added in #1913, #1924.

### Cable types in the same file

Cable types have a CSV file of their own. To keep parts and cables in one list,
tick **Use the materials list file for cable types** (*Settings → Configure
QElectroTech → General → Collections*, off by default).

* **Your cable types come along.** If you have a file of cable types, the window
  **Import cable types** offers to copy them into the materials list when you
  press **OK** in the settings. Types already there are skipped, and the old
  file is left unchanged.
* **What counts as a cable:** a line with a number of cores or core colours, or
  with the category in **Cable category** (`Cable` unless you change it).
* The **Cable** window then reads, adds and edits cables in the materials list,
  and leaves the other parts alone. It uses the names of the materials list for
  its columns. The type shown on the drawing is the textual description, or the
  designation when there is none.
* The *Materials list* window can edit the **Number of cores** and the **Core
  colors** of a part.

Added in PR [#2210](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2210).

### Parts from an online catalogue

The globe button of the *Materials list* window (*Project → Manage material list...*, tooltip *Online Catalog...*)
opens **Online Material Catalog**. It downloads parts and puts them in your
materials list file. The default source is an open catalogue kept by a member of
the community, not by the manufacturers: check the data against their data sheets.

* **Manufacturers** tab: tick whole manufacturers. **Local status** says
  **Not installed**, **Up to date** or **Update available**; **Select updates**
  ticks the last ones. Then **Download & import selected manufacturers**.
* **Articles (Article no. / GTIN)** tab: search, or choose a manufacturer and a
  category, tick single articles and choose **Import selected articles**. Ticks
  stay while you search for the next one.
* **Check / Refresh** asks the source for news. Without a connection the last
  copy is shown.

**Your own entries are safe.** A downloaded part is matched by manufacturer and
article number, else by its GTIN. An entry you made or changed yourself is not
overwritten; the message at the end counts them as *Preserved local edits*.
Nothing is deleted from your list.

**Another source.** The settings button beside **Check / Refresh** shows **Data source URL (index.json)**. Type
the address of your own `index.json`, for example on the company network, and
choose **Apply**. **Reset to default** goes back.

Added in [#2258](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2258).

### Finding a part by its EAN

Order numbers differ from one supplier to the next. An **EAN** (or GTIN) is the
number under the barcode, and it is the same everywhere. Symbols, terminals and
cables have a field **EAN** with their other part fields; for a symbol it is the
last one on the **Parts** tab.

* Choosing a part or a cable type from the materials list fills it in, from the
  column `ean`, else from `GTIN`, the name the online catalogue uses.
* Search for it in the *Materials list* window, or type or scan the whole number
  in **Find part** or in the part field of the label and part window.
* Cable, terminal and PLC lists offer it as a column, `%{ean}` works in composite
  texts, and the project database has it as `ean`.
* A new materials list file has the column `ean`. An existing file gets it when
  you save an entry that has one.
* The additional articles of a symbol have no EAN, and the number is not checked
  for typing errors.

Added in PR [#2303](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2303).

---

## 8. Label and part when a symbol is placed

**Settings > Configure QElectroTech > General > Projects**, group **Folios and macros**, box **Ask the label and the part of a symbol when it is
placed** (off by default). When on, each symbol you place opens the small window
**Label and part**:

* **Label**: the next free label is proposed (`-K2` after `-K1`). For a
  terminal, the next free terminal of the strip (`X1:4` after `X1:3`); type `X2`
  to get the next one of strip X2. Strip X1 of one plant or location and X1 of
  another are two strips: only the terminals of the place you draw in are counted
  (PR [#2280](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2280)).
* **Part number**: completes from the materials list, or search by words as in
  [section 9](#9-find-part). **Choose...** opens Find part. Under the field, the
  part's description and device type are shown.
* The part's device type is given to the symbol, with that part's pin names. A
  symbol labelled like an existing device (a socket's control pin `-XS1`) takes
  the device's next free part and pins (C1, then C2) and its plant and location,
  so the device stays one whole across sheets and boxes.
* The whole is one undo step. **Cancel** leaves the symbol as placed.

Slaves, folio references, pasted content and macros are not asked.

Added in #1934.

---

## 9. Find part

In the **Part number** field, type words in any order: `contactor 24v` or
`overload 4a`. The list under the field shows the matching parts, best first,
with description and maker, and narrows as you type.

* Words are matched in part number, description, manufacturer, device type,
  category and supplier. All words must match.
* One wrong, missing or swapped letter is allowed in words of 4 letters or
  more, two from 10 letters (`contacter`, `scheider`). It works while the word
  is still being typed (`contc`). Short words and anything with a digit (`24v`,
  `9a`) must match exactly, so `24v` never finds `12v`.
* `*` stands for any characters: `LC1D*BD`.
* A full part number, then Return, accepts it at once.

**Choose...** opens the **Find part** window (**Find part for -K1** when the label is
known). It has search words and filters for category, manufacturer, device type,
voltage, current and supplier.

![The Find part window: search word contactor and the filter Voltage 24 V shown as chips, 4 of 11 parts listed with part number, description, manufacturer, category and rating; a star marks the part already used in the project](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/parts-find-part.png)

* Each filter offers only values that still give a result, with a count, such as
  `Relay (14)`.
* Each active filter is a chip you remove with the cross. **Reset filters** and
  **Show all parts** start again. The count reads "N of total parts". Filters
  start fresh each time the window opens.
* If nothing matches, the window names the filters that are on and offers
  **Clear filters** and **Search all parts**.
* **Suits this symbol** (on by default) keeps the parts whose device type draws
  the symbol being placed. It is a chip like any filter. A symbol no part suits
  keeps every part listed.
* A star marks a part already used in the project. Those come first, in the
  window and in the Part field's list.
* Categories are a fixed, translated list (power cable, instrument cable, data
  cable, contactor, relay, power supply, fuse, overload, circuit breaker...).
  The materials list's **Category** column sets it. When empty, it is worked
  out from the description.

Added in #1936, #1937, #1938.

---

## 10. One label in one place is one device

The duplicate labels check reports a socket drawn on two sheets with the same
label as a duplicate component. In its dialog, tick **One designation is one
device; report different part numbers**. Symbols with the same label in the same
place are then one device, and are reported only when their part numbers differ.
The report lists those part numbers. The box is off by default and remembered.
See [Project languages, numbering and checks](project_languages_and_checks).

Added in #1807.

---

## See also

* [Device types](device_types)

* [Project database](project_database)
* [Linking elements](element_linking)
* [Auto-numbering](autonumbering)

> Checked against build `d9e1d3c78` on 2026-12-27 (upstream master with #2283; *Cable types in the same file*: the settings by hand, the rest from the source and the PR. The notice on the EAN field is gone, PR #2303 is merged). Nothing else on the page re-checked.
> Checked against build `5e424a6f0` on 2026-12-25 (upstream master; *Parts from an online catalogue*, by hand: one manufacturer downloaded and imported, both tabs, the data source. Read from source: updates, own entries, no connection. *Finding a part by its EAN* is about an open pull request, tried by hand on a local build of that master with pull requests #2276, #2301, #2302 and #2303 merged in: search by the number and choosing the part; the rest read from source). Nothing else re-checked.
> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; the sentence on strips of the same name in two places: ctest of #2280). Nothing else on the page re-checked.
> Earlier: checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand: **Project → Manage material list...** on a list of ten parts: the window opens with a **Close** button, and a double-click on a part opens it for editing (*Editing entry*, **Save**, **Cancel**). The **Manage...** button in Settings read from source, not run. Nothing else on the page re-checked.
> Checked against build `3a06a1c6d` on 2026-12-01 (read from source, not run in the GUI: the sections added for #2003, #2014, #2012, #2041, #1972, #1980 and #2017). Earlier sections: checked against build `b49ce16c4` on 2026-11-27.

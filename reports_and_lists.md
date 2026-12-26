# Reports and lists

QElectroTech can produce the lists a finished project needs: parts, wires, terminals, cables, PLC points, panel space, marker labels for a label printer, and the symbols of a library. They come from the project database, so folios that are not built yet are counted too.

| You want | Use | Section |
|---|---|---|
| Look at a list, write it to CSV or PDF | **Project → Reports...** | [1](#1-the-reports-window) |
| A list drawn on a folio, kept up to date | **Lists** menu, **Add a device list** and three more | [2](#2-lists-as-tables-on-a-folio) |
| Marker text for a label printer | **Project → Export labels for printing...** | [3](#3-labels-for-a-label-printer) |
| A spreadsheet of a symbol folder | right-click a folder, **Export symbol list...** | [4](#4-symbol-list-of-a-collection-folder) |
| A warning before printing items that lie beside the sheet | **Settings → Configure QElectroTech → General → Appearance** | [5](#5-items-outside-the-sheet) |

---

## 1. The reports window

**Project → Reports...** opens **Reports**. Nothing is saved in the project.

![The Reports window showing the Parts list of the whole project: 263 rows with device, description, model, part number, symbols, sheet and position, and the buttons Refresh, Export to CSV and Export to PDF](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/reports-window.png)
| Control | Does |
|---|---|
| **List:** | Chooses the list. |
| **Place:** | **Whole project**, or one plant or location. |
| **Refresh** | Reads the project again. |
| **Export to CSV...** | Writes the list shown to a CSV file. |
| **Export to PDF...** | Writes the list shown to an A4 landscape PDF. The titles are repeated on every page. |

The line above the table says how many rows the list has. Reading the folios shows a progress dialog.

### The lists

| List | One row per | Columns |
|---|---|---|
| **Parts list** | part | Device, Description, Model, Part number, Symbols, Sheet, Position |
| **Wire list** | wire | Wire, Section, Colour, From, To, Cable, Sheet |
| **Potential list** | potential | Wire numbers, Names, Pins, Connected, First sheet, Sheets |
| **Terminal list** | terminal on a strip | Strip, Position, Terminal, Wires, Connected, Sheet |
| **Cable list** | cable | Cable, Type, Cores, Wired, Length, Sheet, Comment |
| **Cable core list** | cable core | Cable, Core, Wire, Section, From, To, Sheet |
| **PLC input and output list** | PLC entry | PLC, Part number, Entry, Address, Type, Function, Sheet, Position |
| **Panel space list** | place | Place, Parts with a size, Area [m²], Deepest [mm], Parts without a size |

A strip terminal whose pin repeats its number is written `-X1:2`, not `-X1:2:2`.

### Which sheet number the lists show

The **Sheet** columns, and **First sheet** in the potential list, name a sheet
in one of two ways. Which one depends on the sheet's number (the **Sheet:**
field of its title block) and on *Use sheet numbers instead of their position
in the project* (**General → Projects**, on by default), the setting the
[Projects panel](projects_panel#2-how-sheets-are-named-and-grouped) follows:

| The sheet's number | Setting on | Setting off |
|---|---|---|
| typed by hand, such as `20a` or `20.6` | that number: `20a` | its position: `33` |
| made by a formula, such as the default `%id/%total` | its position: `2` | its position: `2` |
| empty | its position | its position |

A number counts as typed by hand when it has no `%` variable in it. So a
project that never changed the default numbering shows the same lists as
before. The rows stay in the project's order either way, and CSV and PDF
exports show the same as the table. **Project → Plants and locations...** is not affected.

Added in #2092 (requested in #2088).

### Panel space list

For each place (`=plant+location`) it adds up the mounting-plate area its parts need.

* The area of a part is **width × height × quantity**, taken from the part's **Parts** tab. The sizes are in mm; the total is shown in m².
* **Deepest [mm]** is the largest depth of any part in the place.
* **Parts without a size** counts the parts that have a part number but no usable size. When it is not zero, the total is incomplete.
* A size must be a plain number (`45` or `45,5`). `45 mm` counts as no size.
* A coil and its contacts are one part, counted in the coil's place, as in the parts list. A part left out of the parts list is left out here. Auxiliary blocks and rail length are not counted.

Added in #1941, #1968.

---

## 2. Lists as tables on a folio

The **Lists** menu can put a list on a folio as a table that follows the project. Edit a label and the table changes. A table too long for its folio continues on further folios, as the parts list does. Each command opens a dialog of the same name.

| Command | One row per | Columns |
|---|---|---|
| **Add a device list** | device | reference, description, designation, article, symbols, first sheet |
| **Add a wiring table** | wire | wire number, both ends as `-K1:A1`, cable, core, sheet |
| **Add a PLC list** | I/O entry | the columns you choose on the **Content** tab (see below) |
| **Add a signal list** | potential | the columns the dialog offers |
| **Add a pin table** | wire on one symbol's terminals | terminal, wire number, where the wire goes, sheet ([below](#the-pin-table-of-one-symbol)) |

The wiring table has the same rows and the same order as the *Wiring list* dialog. Two differences:

* A wire that ends on a junction is listed as drawn. The dialog follows the junction's chain; a table cannot.
* The table writes an end as the designation (`-K1`, with `=plant+location` when set). The dialog writes the plain label.

A table is saved like the parts list: its name and its query. An older QElectroTech shows it empty and does not crash.

Added in #2010.

### A title for the sheets of a list

The **Content** tab of every dialog that puts a list on a sheet, and the dialog
that places a terminal plan, have a field **Sheet title**. What you type becomes
the title of every sheet the list lands on, also of the sheets added for the
rows that do not fit. Leave it empty and the titles stay as they are.

![The Content tab of Add a device list: the sheet title Devices from %{description}, with Insert variable ticked and the list of variables beside it](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/reports-sheet-title.png)

Tick **Insert variable** and pick one from the list beside it. A variable takes
its value from the **first row of each sheet**: `IO list %{label}` reads
*IO list A01* on one sheet and *IO list A02* on the next.

* The variables are those of the list you are adding, for example `%{device}`,
  `%{description}` or `%{folio_number}` for a device list.
* A variable the list does not have is reported under the field.
* The list and its titles are one undo step.
* The field is only there while you add the list, not in the properties of a
  table already on a sheet.

Added in PR [#2209](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2209).

### The summary as a contents page

The summary table (**Lists → Add a summary**) lists the folios. Its query dialog has a tick box, **A heading row before each folio group and sub-group** (off by default). Ticked, the table has a row of its own with the name of each [folio group](folio_groups), then of each sub-group, above its folios, so it reads as a contents page in two levels.

![A summary table with heading rows: Packing line, Cabinet CP1 set in under it, Power set in under that, then the folios](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/folio-groups-summary.png)

* A name with levels (`PlantA / LocX`) gives a heading for each level that changed, each set in four spaces under the one above. Folios with no group come under **No group**.
* The heading is written in the first column. The groups are those the folios' title blocks show: their own, else their plant and location.
* It is saved with the table (`group_headings="true"`) and works for a summary whose query reads only the folio list; a hand-written query with a join, sub-query or union gets no headings.

Added in #2187, #2188.

### The pin table of one symbol

A drive or a power supply is often drawn as a plain box. A **pin table** beside it says what each of its terminals is wired to.

Select **one** symbol and choose **Lists → Add a pin table**, or the same command in the right-click menu. A window asks how the table should look, as for the other lists. Untick **Adjust the size of the table to the sheet** for a small table. It arrives at the top left of the sheet; drag it beside the symbol. The table is called *Pins of* and the label of the symbol.

![A pin table on a sheet: one row per wire, with the terminal, the wire number, where the wire goes such as -K2:A1, and the sheet](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/lists-pin-table.png)

* **One row per wire**, in the order of the symbol's terminals. A terminal with two wires has two rows.
* **A terminal with no wire is not listed.**
* A terminal with no name is listed by its place in the symbol: 1, 2, 3...
* The table follows the wiring and the labels. It belongs to that very symbol, also after it is relabelled or moved.
* It is saved like the other tables, and an older QElectroTech shows it empty.

Added in [#2231](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2231).

### The PLC list: choose the columns

Unlike the other lists, **Add a PLC list** has a **Content** tab where you choose and order the columns, as in the materials list. **Available information** is on the left, **Information to display** on the right; the arrow buttons (**Add selection**, **Delete selection**, **go up the selection**, **go down the selection**) move columns across and up or down. **Custom SQL Query** lets you write the query yourself.

Columns on offer: Label, Plant (=), Location (+), Manufacturer, Order number, Article number, Model, Textual description, Supplier, Type PLC, PLC address, PLC function, PLC comment, PLC cross-reference, Position, Sheet position and Sheet number, and the type written out in full (the entry that follows Type PLC in the list).

* **One page per PLC master.** A page holds the channels of one card, and the next card starts on a new page even when the page before is not full. A card with more channels than one sheet holds fills a sheet and carries on, and the next card starts on a fresh page after it.
* **PLC cross-reference** says where the channel's symbol stands on the drawing (`12.3`: sheet 12, column 3), worked out as the drawing works out its own cross-references. Each channel has its own, where the one stored on the master reads the same on every channel.
* The type written out in full writes the type out beside the abbreviation, for example `DI` and `Digitaler Eingang`. The words come from the symbol drawn for the channel, so a channel with no symbol drawn keeps this column empty while the abbreviation stays.
* The card's own data (label, plant, location, maker, part number, description, supplier) is repeated on each of its channels.
* The pages take a few seconds each on a large project, so the cursor shows a wait cursor meanwhile.
* The rows come from the project database view `qet_plc_list`, which you can also use in a query (see [The project database](project_database)).

Added in #2012.

### The terminal list

(PR [#2067](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2067))

**Lists → Add a terminal list** puts the project's terminals on a sheet as a table, the way the cable list is put there. It follows the project: edit a terminal's label and the table changes.

From a script, `qet.exportTerminalList(path)` writes the terminal list to a CSV file with the default columns; see [JavaScript Scripting](scripting).

![The terminal list placed on a sheet, one row per terminal with the columns Folio, Label (terminal), Terminal strip, Terminal number, Wire and Position](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminals-wires-terminal-list-sheet.png)

* **One row per terminal symbol.** The rows are read from the terminal symbols on the sheets, so a terminal that is in no terminal strip is listed too. A project drawn without the terminal strip manager still gets its list.
* **Order.** Terminal strip by terminal strip, and inside one strip by label. Tick **Sort in plan order** to follow the plan as it is drawn instead (folio by folio, then by position); the strip still comes first. The tick box starts where you last left it, and is not a setting in *Configure QElectroTech*.
* **Page breaks fall at the end of a terminal strip**, never in the middle of one, however much room the sheet has. A table too long for its sheet continues on further sheets, as the other lists do.
* **Fit table to sheet** and **Apply geometry to all tables linked to this one** refit the whole chain of pages.

#### Choose the columns

The dialog has the usual **Display** tab and a **Content** tab. On the **Content** tab, **Available columns** is on the left and **Table columns** on the right; the arrow buttons add a column, remove it, and move it up or down, and a double-click moves a column across too. The columns appear in the order shown on the right. **A table placed without choosing any column is an empty table**, as with the other lists, so choose at least one.

![The Content tab of the Add a terminal list dialog: Available columns on the left, Table columns on the right, a Sort in plan order tick box and the Configuration box](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminals-wires-terminal-list-columns.png)

| Column | Shows |
|---|---|
| Folio, Sheet number | the sheet the terminal is drawn on (its folio as the title block shows it, and its place in the project) |
| Label (terminal), Terminal strip, Terminal number | the terminal's label, and the strip and number it names |
| Cable and core, Cable type | the cable landing on the terminal, and its type |
| Label (target), Location (target), Plant (target) | where that cable goes: three columns, one each for label, location and plant, so an empty field cannot shift the others |
| Wire | a wire that is not a cable's core: type, colour and section |
| Internal target | what the other end of that wire is called |
| Position | where the terminal sits on its sheet, as a cell address such as `H2` |
| Stage, Type, Form, Color, Section (mm²), Width (mm) | the terminal's own data |
| Manufacturer, Order number, Internal number, Model, Supplier | the symbol's information fields |
| Bridge | one dot for each bridge lying over the terminal |

A core of a cable stays out of the two wire columns: where a cable goes is what the target columns say. A table saved with the old single *Target* column reads back as the three columns it is made of.

The **Configuration** box at the bottom of the tab saves the chosen columns under a name and loads them again (the folder button loads, the disk button saves), in the same file the cable list and the summary keep their column sets in.

A terminal list already on a sheet: select it and its properties show **Edit columns...** (the same two lists, applied at once and not undoable) and **Refresh**.

#### Export to CSV

**Project → Export the terminal list to CSV format**, which is also in the **Lists** menu, opens **Export the terminal list as CSV**. It has the same two column lists, the **Layout** option **include headers** (ticked), a **Preview** button and a table showing what will be written. If you confirm without choosing columns, every column is exported (unlike the table on the sheet). The file is `terminal_list_<project title>.csv`, in the project's folder by default, written as UTF-8 with a byte-order mark so a spreadsheet opens it correctly. The save dialog also offers **Excel workbooks (*.xlsx)**; every cell is text, so terminal numbers such as `1-2`, `01` or `1E3` stay as written. See [Building a nomenclature query](nomenclature_query#saving-as-an-excel-workbook).

Added in #2067.

---

## 3. Labels for a label printer

**Project → Export labels for printing...** writes one label per line, as CSV, for label printer software. A value that holds `;` or `,` stays in its cell.

| Choice | Lists |
|---|---|
| **Device tags (one per device, in folio order)** | One tag per device, not per contact. Terminals are left out. |
| **Terminal markers (strip by strip, in strip order)** | Strip by strip, in the strip editor's order. Then terminals on no strip, by label (`X2:9` before `X2:10`). |
| **Cable numbers (in folio order)** | One per cable. |
| **Wire numbers (one per wire)** | Sorted `2` before `10`, as *Export the list of names of wires* does. |

**Full designation (=plant+location-tag)** writes `=plant+location-K1` instead of `K1`. It does not apply to wire numbers. The dialog says how many labels there are and shows the first. **Save as CSV...** writes the file. Spare terminals with no label are skipped, so a printed run has no blank for them.

From the command line:

```
qelectrotech --export-labels <project> <out.csv|.xlsx> devices|terminals|cables|wires [--full-designation]
```

The label list's save dialog also offers **Excel workbooks (*.xlsx)**, and a name ending in `.xlsx` on the command line writes a workbook: every cell is text, so `-K1`, `1-2` and `01` stay as written. See [CLI reference](cli_reference#excel-workbooks-from-the-list-exports).

Added in #1988.

---

## 4. Symbol list of a collection folder

Right-click a folder in the collections panel and choose **Export symbol list...**. It writes a spreadsheet of every symbol and macro in the folder. A progress dialog with **Cancel** shows while it reads.

| Column | Holds |
|---|---|
| `name`, `folder`, `file` | the symbol and where it is |
| `kind` | `symbol` or `macro` |
| `type` | the link type of the symbol |
| `class_letter` | the letter that placing the symbol gives it |
| `terminals`, `terminal_names`, `unnamed_terminals` | how many terminals, their names, how many have no name |
| `labels` | the labels a macro places |
| `error` | why a file could not be read |

It shows at a glance which symbols lack terminal names or a class letter. A macro is one row, and its folio report arrows are not listed. The file uses `;` and UTF-8 with a byte order mark, like the parts list, so Excel opens it in any language.

From the command line: `qelectrotech --export-library <folder> <out.csv>`.

Added in #1989.

---

## 5. Items outside the sheet

Anything that lies wholly or partly outside a folio's sheet (its border and title block) is cut off or left out when the folio is printed or exported. With **Warn about items outside the sheet** on, printing, PDF export and image export first list what lies outside, folio by folio, and ask **Go on anyway?**:

```
Folio 5 (Kitchen): -K1, a text
```

* Symbols are named by their label, or their name. Texts, shapes, pictures and tables are named by their kind. Wires and hidden items are left out.
* At most ten folios are listed; the rest are counted (`... and 3 more folio(s)`).
* **Saving** does not ask. It only mentions the folios in the status bar.
* The setting is **Warn about items outside the sheet**, under **Settings → Configure QElectroTech → General → Appearance**, group **Drawing on the sheet**. It is on by default.

Added in #1639.

---

## See also

* [Project languages, cell numbering and checks](project_languages_and_checks): the Check panel and the other project checks
* [Device types](device_types)
* [Plants and locations](plants_and_locations)
* [Folio groups](folio_groups) (headings in the summary)
* [Terminal strips](terminal_strips) (the strips the terminal list is sorted by)
* [Building a custom nomenclature or summary table](nomenclature_query)
* [Printing and exporting](printing_and_export)
* [CLI reference](cli_reference)

> Checked against build `d9e1d3c78` on 2026-12-27 (upstream master with #2283; *A title for the sheets of a list*, by hand: the field, the variables of a device list and picking one. The titles on the sheets, the warning and the undo step from the PR and the source). Nothing else on the page re-checked.
> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; by hand: **Add a pin table** from **Lists** and from the right-click menu on a drive with eight wired terminals. A terminal with two wires, with none or without a name read from source). Nothing else on the page re-checked.
> Earlier: checked against build `7e82f9b88` on 2026-12-19 (the `--export-labels` ... `.xlsx` run by hand on that build; the text for this change from the export run by hand on that build, see the CLI reference; the save dialogs read from source). Earlier: checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand: **Lists → Add a summary** with **A heading row before each folio group and sub-group** ticked on a 15-folio project with groups of two levels, the result exported as a picture; the rules for names with levels and **No group** read from `projectdbmodel.cpp`.
> Earlier: checked against build `e5efd62e9` on 2026-12-06 (master `6d5e9385d`, with #2092 merged, plus PR #2099; full suite 375/375, `tst_projectreports` included; the not-yet-merged notice taken out). Earlier: checked against build `245dc067a` on 2026-12-06 (ctest `tst_projectreports`, `sheetsByTheirOwnNumber` included, on the PR #2092 branch: the subsection *Which sheet number the lists show*; the setting name read from source). Earlier: checked against build `7d5728e20` on 2026-12-05 (by hand: **Lists → Add a terminal list** and **Project → Export the terminal list to CSV format** were found in the menus, the dialog's Display and Content tabs were opened, columns chosen and the table placed on a sheet. Page breaks at a strip's end, the order, the CSV dialog and the file name are taken from the program source). Earlier sections: checked against build `3a06a1c6d` on 2026-12-01.

# Layers

A busy drawing mixes lines, notes, pictures, symbols and wire numbers. **Layers** let you give each group of things a name and then show, hide, lock, recolour or leave out of the printout a whole group at once. Typical uses: a *Building* layer with the floor plan behind the circuit, a *Comments* layer that is on screen but never printed, or a *Locked* layer for a company logo nobody should move by accident.

Layers are named and saved **in the project**. They are different from the *Display* menu, which hides whole kinds of items everywhere but remembers nothing (see **[Showing and hiding kinds of items](showing_and_hiding_items)**). A project that never uses layers looks, prints and saves as it always did.

Source: `sources/drawinglayers/`, `sources/ui/layersdialog.cpp`.

---

## 1. Opening the Layers dialog

Choose **Project > Layers...**. The dialog is also reachable from the **Layers** button at the right-hand end of the status bar: its popup lists every layer with a tick box (a quick show/hide) and a **Layer settings...** entry that opens the dialog.

The dialog has three parts:

- **Layers**: the table of layers, with a **Filter** box (type part of a name or description) and the buttons described below.
- **Elements on selected layer**: what is on the layer picked above (section 7).
- **Layer groups: the layers to show together**: a collapsed section, click its arrow to open it (section 5).

![The Layers dialog with the eight built-in layers and a few layers of our own](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/layers-dialog.png)

Every change you make in the dialog is an undoable edit of the project.

## 2. The built-in layers

Eight layers exist in every project. They are marked as built in: you cannot rename or remove them, but you can switch them on or off, lock them, recolour them and change their description.

| Layer | Name | What it controls |
|---|---|---|
| `10` | Frame and title block | the sheet border, its row and column headers and the title block, on every sheet |
| `20` | Wire numbers | the texts on wires |
| `30` | Symbol texts | the editable texts of every symbol (label, terminal numbers, information fields) |
| `40` | Cross-references | the cross-references drawn under coils and contacts |
| `50` | Graphics | lines, rectangles, ellipses, polygons, paths and free texts: new ones start here |
| `60` | Pictures | pictures: new ones start here |
| `70` | Installation symbols | nothing by default; for symbols you put there yourself |
| `80` | Building | nothing by default; for floor plans and the like |

Layers `10` to `40` work on a *kind* of item across the whole project. You cannot put an item on them by hand. Layers `50` to `80` are ordinary places that happen to exist from the start: you can assign items to them like to any layer of your own, but cannot rename or remove them.

New lines, shapes and free texts go on `50`, new pictures on `60`. Items from a project saved before layers existed have no layer at all and always show.

## 3. Layers of your own

Click **Add new layer...**, type the **Name of the layer** (names must be unique), then fill in the row.

| Column / flag | Meaning |
|---|---|
| **Layer** | the name. Change it with **Rename layer...** |
| **Description** | free text, editable in the table. Shown beside the name in menus and lists |
| **Color** | click the button to pick a colour that **replaces** the colour of every item on the layer. Right-click it for **Choose color...** or **Reset to individual color**. The items keep their own colour underneath: reset and they are as before |
| **Shown** | untick to hide everything on the layer, on screen, in print and in exports |
| **Print** | untick to keep the layer on screen but leave it out of printing and PDF |
| **Locked** | tick to stop the items from being selected, moved or edited (section 8) |

Buttons beside the table:

| Button | What it does |
|---|---|
| **Add new layer...** | creates a layer |
| **Rename layer...** | renames a layer of your own, and the items on it follow |
| **Remove layer** | deletes it. If items are still on it, you are asked first; they stay on the sheet, with no layer |
| **Add to layer** | puts the items now selected on the sheet onto the layer picked in the table |
| **Remove from layer** | takes the selected items off their layer |
| **Import...**, **Export...** | see section 6 |
| **Load standard layers** | adds the standard set (section 6) |

## 4. Putting items on a layer

An item can be on **one** layer. Things that can be on a layer: lines and other shapes, free texts, pictures, structure boxes, the editable texts of a symbol, and symbols. Wires and tables cannot.

There are four ways to do it.

1. **Right-click** one or several selected items and choose **Assign to layer**, then a layer, or **<None>** to take them off.
2. **Selection properties.** The properties panel of a shape, a free text, a picture, a symbol or of several symbols has a **Layer** drop-down. For several items of different layers it says **Multiple values** until you choose one.
3. **The dialog.** Select items on the sheet, pick a layer in the table, click **Add to layer**. **Remove from layer** does the opposite. The dialog stays open, so you can go on selecting.
4. **A symbol's own default layer** (below).

![The right-click menu on a free text, with the Assign to layer submenu open, listing the layers (Cabinet, a coloured layer, has a coloured square)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/layers-assign-menu.png)

### A symbol that arrives on its own layer

In the **[element editor](element_editor)**, the symbol's properties have a **Default layer** drop-down, which you can also type into. When that symbol is placed in a project, it goes on that layer.

If the project has no such layer, what happens depends on the project's **Unknown symbol layer** setting, in the **Project properties** dialog (**General** page):

| Setting | When a symbol with an unknown layer is placed |
|---|---|
| **Ask every time** | a dialog, **Unknown layer**, offers the choices below. This is the default |
| **Create new layer automatically** | the layer is created, with no description |
| **Assign to existing layer:** | the symbol goes on the layer you pick in the box beside it |
| **Place without a layer** | the symbol is placed as if it had no default layer |

The dialog offers **Create new layer "..."** (with an optional **Description:**), **Assign to existing layer:** and **Place without a layer (default)**. Tick **Use this choice as default for further unknown layers in this project (do not ask again)** to turn the question into one of the settings above; the ask can be turned back on in Project properties.

## 5. Layer groups

A **layer group** is a named list of layers meant to be shown together, for instance *Power circuit* or *Printout*. Open the **Layer groups: the layers to show together** section in the dialog:

- **Add...** makes a group; tick the layers it contains in the list beside it.
- **Show this group** switches the layers of the group on and all the others off. Nothing is deleted; show the other layers again with the **Shown** boxes.
- **Remove** deletes the group (not its layers).

The print window offers the same groups (section 9).

## 6. Presets, import and export

**Load standard layers** adds a set of ready-made layers and one group. Layers you already have with the same number are kept (an empty description is filled in).

| Layer | Description | Printed |
|---|---|---|
| `100` | Graphics.General | yes |
| `101` | Graphics.Wide lines | yes |
| `102` | Graphics.Thin lines | yes |
| `107` | Graphics.Dimensions | yes |
| `108` | Graphics.Texts | yes |
| `109` | Graphics.Comments | **no** |
| `201` | Graphics.Folio border | yes |
| `307` | Symbols.Structure boxes | yes |
| `400` | Element texts.Device tags (BMK) | yes |
| `405` | Conductor texts.Wire numbers | yes |
| `420` | Element texts.Cross-references | yes |

The group **Without device tags** shows everything except layer `400`.

The table is the set QElectroTech ships. You can define your own set and have it put in every new project, see the next section.

### Your own standard layers, and new projects

(PR [#2156](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2156)) **Settings > Configure QElectroTech > General > Projects**, at the bottom, has a group **Layers**:

![The Layers group of the Projects tab: the tick box Automatically add standard layers to new projects, ticked, and the button Define standard layers...](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/layers-standard-settings.png)

| Control | What it does |
|---|---|
| **Automatically add standard layers to new projects** | **on by default**. A project made with **File > New** starts with the standard set already loaded, as if you had pressed **Load standard layers** in it. Taken when you press **OK** of the settings |
| **Define standard layers...** | opens the dialog below. What you set there is what **Load standard layers** in the Layers dialog loads, in every project, and what the tick box above adds to new projects |

Only a project made with **File > New** gets the layers. A project you open, one made from a project template and one made without the interface (command line, scripts) are left alone, so an older `.qet` is saved unchanged.

![The Define standard layers dialog: the built-in layers 10 to 80 marked with an asterisk, then the layers 100 to 400 of the shipped set, with their description, colour, show, print and locked columns](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/layers-define-standard.png)

The dialog lists, in one table, the eight built-in layers `10` to `80` (marked with `*`; the footnote says "* Standard layers cannot be renamed or removed.") and your standard layers `100` and up. It starts from the set in force, which is the shipped one until you save your own.

| Control | What it does |
|---|---|
| **Filter** | hides rows whose layer name or description does not contain the text |
| **Description** | edit in the cell. On a built-in layer it is the text a new project shows for it (an empty description leaves the project's own) |
| **Color** | click for a colour dialog (**Layer color for "<layer>"**); right-click for **Reset to individual color** (the button reads **Default**: each item keeps its own colour) or **Choose color...** |
| **Show**, **Print**, **Locked** | the layer's state when a project loads the set, built-in layers included |
| **Add new layer...** | asks for a name (for example `100` or `Dimensions`) and then an optional description. A name that is a built-in layer, or already in the list, is refused |
| **Rename layer...**, **Remove layer** | for your own layers; greyed out for the built-in ones |
| **Import...**, **Export...** | read or write the list as CSV or XML (**Layer files**), the same formats as section 6's Import and Export. An import replaces the list in the dialog; nothing is kept until **OK** |
| **Reset to defaults** | the shipped list again; on **OK** your saved set is dropped and the shipped one is back |
| **OK**, **Cancel** | **OK** saves the set in your settings at once (not at the settings dialog's OK); **Cancel** discards the changes |

When a set is loaded into a project the built-in layers take the description, colour, show, print and locked state from the set (an empty description keeps the project's); your layers are added, and a layer of the project with the same name is kept, its description filled in if empty. The groups are added as before. The set is kept per user, not in a project file.

**Export...** writes the layers to a file you name; **Import...** reads one.

| Format | Extension | Holds |
|---|---|---|
| CSV | `.csv` | one layer per line with the columns `Name,Description,Visible,Printable,Locked,Color` |
| XML | `.qetlayers` or `.xml` | the same plus the groups |

**Import...** also reads CSV with tabs or semicolons between the columns (a spreadsheet's *Tab-separated* export works). Columns are found by their heading: *name*, *layer* or *Ebene*; *description*; *color*; *visible*, *shown* or *sichtbar*; *print*; *lock*. A file with no heading row is read as name, then description. Layers that already exist are updated, new ones are added, and you are told how many were imported.

## 7. Listing what is on a layer, and jumping to it

Click a layer in the table. **Elements on selected layer** lists everything on it across all sheets, with the columns **Folio**, **Type** and **Element / Text**. For the *Frame and title block* layer it lists the sheet borders.

- Double-click a row to go to that item: its sheet opens and the item is selected.
- Select several rows (Ctrl+A selects them all) and click **Show** to select them all on their sheets.
- **Remove from layer** takes the selected rows off the layer; **Delete** deletes the items themselves (one undo step). **Select all** is the same as Ctrl+A. The right-click menu on the list offers the same four actions.

## 8. Locked layers

Tick **Locked** and everything on the layer becomes untouchable: it cannot be selected, dragged or opened with a double-click, so it cannot be moved by accident while you work on top of it. Locking a built-in layer (say, `10`) locks that kind of item everywhere.

Hover over a locked item and a small badge with a padlock and the layer name appears by the pointer. Right-click it for **Unlock layer "..."**, which clears the **Locked** flag again.

Locking is a working aid, not security: anyone can untick the box.

## 9. Printing, PDF and DXF

### Printing and PDF

The print window gets a **Layers** tab, next to **Sheets to print**, listing every layer with **Show** and **Print** boxes and **Check all** / **Uncheck all**. Changes affect the preview and the printout only; they are dropped when you close or cancel the window and the project's own layers come back. If the project has layer groups, a drop-down above the preview (default **Layers as shown**) previews a group.

A layer whose **Print** box is off is left out even if it is shown on screen. What is hidden is left out too.

### DXF export

**[DXF export](dxf)** puts the items on layers named after yours, in the form `number - description` (for instance `100 - Graphics.General`; characters DXF does not allow, such as `/` and `:`, become `_`). The layer's colour override and its **Locked** flag are carried into the file's layer table, and hidden layers are left out. Items on no layer use the standard `QET_` layers described on that page.

## 10. What is saved

Layers are saved in the project file, as a `layers` block with the layers, their flags, the groups and the unknown-layer setting, and a `layer` attribute on each item that is on one. **A project that has never had a layer customised saves no `layers` block.** Lines, shapes, free texts and pictures drawn since this feature carry their `50` or `60` in a `layer` attribute.

- **Old projects** open as they were: no layers, everything shown and printed.
- **Older versions of QElectroTech** ignore the layer data they do not know. The drawing opens with every item visible and unlocked, and saving the project in such a version is likely to lose the layer data (not tested).
- Nothing has to be converted: the layer data is extra information added to the project file.

## 11. Limits

- An item is on one layer only.
- Wires and tables cannot be placed on a layer. Hiding the layer of a text or symbol never changes the wiring, numbering or lists, because those are worked out from the whole project, not from what is shown.
- The right-click **Assign to layer** menu does not offer `10` to `40`; they act on a kind of item, not on items you pick.
- Ticking a kind off in **Display ▸ Display** and switching a layer off both hide an item; an item shows only when neither does.

---

## See also

- **[Showing and hiding kinds of items](showing_and_hiding_items)**: the *Display* menu, for whole kinds of items at once
- **[DXF import & export](dxf)**: the layers in an exported DXF
- **[Printing and exporting](printing_and_export)**
- **[Element editor](element_editor)**: a symbol's default layer
- **[Pictures on a sheet](pictures)**

> Checked against upstream master `98d04e2a9` (build-fast of that tree) on 2026-12-14, by hand: the Layers group in Configure QElectroTech > General > Projects (tick box on by default) and the Define standard layers dialog were opened and read, with the asterisks on layers 10 to 80 and the footnote. Not run: saving a set, Import, Export, Reset to defaults and the effect on a new project, which are read from `drawinglayers.cpp`, `layersdialog.cpp` and `QETDiagramEditor::newProject()`.

> Checked against build `3a06a1c6d` on 2026-12-01 (by hand): Project > Layers..., the
> right-click Assign to layer menu and the Layer field of the selection properties.
> The status-bar popup, locking, printing, DXF, import/export, the symbol's default
> layer and the missing-layer question are taken from the program source.

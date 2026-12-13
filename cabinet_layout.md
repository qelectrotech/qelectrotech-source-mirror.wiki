# Cabinet layout

The **Cabinet layout** menu draws the mounting layout of a control cabinet on an ordinary folio, to scale: the mounting plate, the DIN rails and cable ducts on it, the devices of your schematic as rectangles of their real size, and the terminal strips. From that drawing you can check the layout, export the drilling pattern as DXF, export a wire list, look at the cabinet in 3D, and work out a guide value for the heat inside the enclosure.

Everything is built from what the project already holds (device labels, their informations, the terminal strips) and from what you type. Nothing is fetched online and no manufacturer data is shipped. A project that never uses the menu is saved exactly as before.

Source: `sources/panel/`. An example project with a plate, a rail, ducts, a terminal strip and four devices is in the QElectroTech sources: **`examples/cabinet_layout_3d.qet`** with its STEP models in `examples/cabinet_layout_3d/` (PR [#2089](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2089)).

![The cabinet layout folio of the example project: a mounting plate with ducts around it, a DIN rail, four devices and a terminal strip](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/cabinet-layout-folio.png)

The menu, in the order of the walk-through below:

| Entry | Section |
|---|---|
| **Build cabinet layout...** | [1](#1-the-assistant) |
| **Insert mounting surface...** | [2](#2-the-mounting-surface) |
| **Insert DIN rail...**, **Insert cable duct...**, **Insert DIN rails and cable ducts...** | [3](#3-din-rails-and-cable-ducts) |
| **Place devices from the schematic...**, **Place terminal strips...** | [4](#4-devices-and-terminal-strips) |
| keeping a footprint linked to its schematic device (a setting) | [4b](#4b-footprints-linked-to-their-schematic-devices) |
| **Insert cut-out...**, **Insert keep-out area**, **Drilling view** | [5](#5-cut-outs-keep-out-areas-and-the-drilling-view) |
| **Layout check** | [6](#6-the-layout-check) |
| **Export drilling patterns (DXF)...**, **Export wire list (CSV)...** | [7](#7-exports-dxf-and-wire-list) |
| **3D view...**, **Assign STEP model...** | [8](#8-the-3d-view) |
| **Heat balance of the enclosure...** | [9](#9-heat-balance-of-the-enclosure) |

---

## 1. The assistant

**Cabinet layout > Build cabinet layout...** opens one window beside the folio that leads through the steps in order and shows which are done (a tick, or a grey dot while a step has nothing yet). It is a shortcut to the menu entries below, not a different feature. (PR [#2075](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2075))

| Step | Button | Same as |
|---|---|---|
| 1. Mounting surface | **Insert...** | Insert mounting surface... |
| 2. DIN rails and cable ducts | number of rows, width of the ducts, **Insert** | Insert DIN rails and cable ducts... |
| 3. Devices from the schematic | **Place...** | Place devices from the schematic... |
| 4. Terminal strips | **Place...** | Place terminal strips... |
| 5. Check | **Layout check** | Layout check |
| 6. Manufacturing | **DXF...**, **Wire list...** | the two exports |

## 2. The mounting surface

(PR [#2065](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2065)) **Cabinet layout > Insert mounting surface...** draws a plate, door or wall of its real size.

| Field | Meaning |
|---|---|
| **Designation** | its name; the dialog proposes the first free `-MP<n>` of the project |
| **Width**, **Height** | in mm |
| **Sheet thickness** | in mm; used by the 3D view |
| **Scale** | **Fit to the folio**, or a fixed number of mm per drawing unit |
| **Zero point** | the corner the DXF measures from: **bottom left**, **top left**, **top right** or **bottom right** |
| **Article** | free text |

If the current folio already holds a schematic, the surface goes on a **new folio** (the dialog says so), in one undo step with that folio. A folio can hold several mounting surfaces.

A part of the layout is a normal rectangle shape that carries extra layout data in the project file; an ordinary shape stays an ordinary shape. Select a part and the **Selection properties** panel shows its own page (designation, size, fixing row, scale, zero point, free article text); a double click opens the same page. Every step of the menu is one undo step.

## 3. DIN rails and cable ducts

(PR [#2065](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2065)) Each rail or duct is cut to length and carries a row of fixing holes.

- **Insert DIN rail...** and **Insert cable duct...** ask for: **Designation**, **Orientation** (horizontal or vertical), **Length**, **Width**, **Height above the surface**, **Position of the centre line**, **Fixing** (**Tapped hole** or **Through hole**), **Fixing size**, **Hole spacing** (0 puts a hole at each end only; a spacing below 1 mm counts as 0, with a warning), **End distance**, **Rows of holes** (one or two) and **Article**.
- A new DIN rail starts as the 35 x 7.5 mm profile (EN 60715) with M5 holes every 100 mm; a new duct starts 60 mm high with M4 holes every 250 mm. How rails and ducts are fixed is not standardised: these are only starting values, change them to your parts.
- **Insert DIN rails and cable ducts...** does the whole grid in one step: **Rows of devices** and **Width of the ducts** give ducts along the edges and between the rows and one DIN rail per row. It reports when the surface is too small for that many rows. Move or stretch the parts afterwards.

## 4. Devices and terminal strips

(PR [#2065](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2065)) **Place devices from the schematic...** lists the devices of the project (one per label) in a table with **Width mm**, **Height mm** and **Depth mm**. Each device becomes a rectangle of its size, put side by side on the DIN rails; what does not fit goes on the free surface. A device already placed is marked "(already placed)". A device larger than the surface is reported and not placed.

The sizes come from the device's informations (table in [section 10](#10-element-informations-the-feature-reads)) or from what you type in this dialog. **A device without a size is not placed.**

**Place terminal strips...** lists the terminal strips of the project with their number of terminals and **Length mm**. The length is the sum of the widths of the terminals in the terminal strip editor (see [terminal_strips](terminal_strips)); a terminal without a width counts as the editor's reference width. **Height of the terminals** says how far they reach across the rail. A strip with no DIN rail that has room for it is reported.

**Holes.** A device screwed to the plate leaves the holes of a drilling pattern its symbol may hold (a `<drillingpatterns>` block in the element definition, written by hand; the information `mount_variant` names the pattern to use, otherwise the DIN rail one on a rail, otherwise the first one with holes). A device on a DIN rail leaves no holes. A hole outside the surface or in a keep-out area is left out, with a warning.

## 4b. Footprints linked to their schematic devices

(PRs [#2104](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2104) and [#2134](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2134)) By default a footprint placed by **Place devices from the schematic...** is a copy: it only remembers the device's label in `panel_of`, so renaming the device or changing its article leaves the footprint as it was. A setting links the two by the device's uuid instead.

![The Mouse and input tab of Configure QElectroTech with Keep 2D cabinet footprints in sync with their schematic devices ticked](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/cabinet-footprint-setting.png)

Tick **Settings > Configure QElectroTech > General > Mouse and input > Drawing and moving > Keep 2D cabinet footprints in sync with their schematic devices**. It is **off by default** and applies to the whole program (the key is `diagrameditor/sync_panel_footprints`). A project that never uses it, or a footprint placed while it was off, is saved as before.

### What the link is

With the setting on, **Place devices from the schematic...**:

- writes the device's uuid into each footprint (`panel_source_uuid`) and copies its **Manufacturer**, **Order number** and **Internal number**;
- lists two devices that carry the same label separately, and marks one "(already placed)" by its uuid, not by its label;
- takes the size from the device's own **Width [mm]** and **Height [mm]** information when they are filled in, before `width_mm` and `height_mm` of section 10.

A link is made only to a device placed once in the project. A footprint made by an older version (placed from the generated `cabinet_layout` drawings, without a link) is still found through its `panel_of` label, as long as exactly one schematic device carries it.

### What follows what

| You change | On the schematic device | On its footprints |
|---|---|---|
| the **Label** of the device | the new label | the same label, in the same undo step |
| the **Label** of a footprint | the label is written to the device | the new label |
| the device's **numbering formula** or an automatic renumbering | the new number | the footprint takes it |
| the label of a footprint whose device **has a numbering formula** | unchanged; the status bar says "<label> follows a numbering formula. Change its numbering on the schematic." | the old label comes back |
| the **Order number**, **Internal number** or **Manufacturer** | the new value | the footprint looks for the drawing of the new article (below) |
| **Width [mm]** or **Height [mm]** | the new value | each footprint is resized in place (below) |

Every row is one undo step that covers both drawings.

### Changing the article

The number used to look for a drawing is the **Internal number** if that is what changed, else the **Order number**; a changed **Manufacturer** uses the Internal number if the device has one, else the Order number. The footprint is replaced by a drawing that:

- belongs to this project (a footprint already placed on a layout, or one stored in the project's own collection),
- is a footprint drawing without terminals,
- carries the same manufacturer and the same number, with a known width and height,
- was made at the **same scale** as the mounting surface the footprint is on.

If **exactly one** such drawing exists, the footprint takes it and keeps its **position, rotation, uuid and text fields**; other footprints that use the old drawing are not touched. The old article stays in the project, so changing back finds the old drawing again.

If none or several match, nothing is replaced, the footprint keeps its drawing and is marked as waiting for the new reference, and the status bar says for 12 seconds "<label>: no unique 2D footprint for <manufacturer number>. The previous drawing was kept."

### Resizing from the article

Editing **Width [mm]** or **Height [mm]** of the device scales each linked footprint **that has no terminals** to the new size. It keeps its insertion point and its rotation, and its text fields move with the new size. Undo restores the old size in both views. The size is stored per footprint, so another device that uses the same drawing keeps its own dimensions. If a size is not a positive number, nothing is resized.

### When the device goes

If the schematic device is deleted, the footprint keeps its link, so undoing the deletion reconnects them. Until then the footprint takes a label typed on it alone, and the status bar says "The schematic device of <label> could not be identified." Saving a footprint drawing from the symbol editor keeps its stored article references, so the drawing can still be found afterwards.

---

## 5. Cut-outs, keep-out areas and the drilling view

(PR [#2065](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2065))

- **Insert cut-out...**: **Kind** (**Round hole**, **Tapped hole**, **Rectangle**, **Slot**), **Diameter / width**, **Height** (0: as high as wide), **Corner radius**, **Centre x**, **Centre y**, **Designation**. Changing a cut-out between round and rectangular changes what the folio draws, so the drawing always shows what the DXF will hold.
- **Insert keep-out area**: an area where no hole may be drilled.
- **Drilling view** (a tick entry): draws every hole, the outlines of the devices and the keep-out areas over the layout. It is a view only and is not saved.

## 6. The layout check

(PR [#2075](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2075)) **Cabinet layout > Layout check** opens a side panel (the **Layout check** dock) with one line per finding. Click a line to select the part on the folio. **Check again** reads the layout again; the summary above the list says "No findings." or how many there are. Devices and terminal strips of the project that are not on a layout yet are listed as a note.

![A device pushed onto its neighbour: the Layout check panel names the two parts and the size of the overlap, and the part is selected on the folio](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/cabinet-layout-check.png)

| Finding | Meaning |
|---|---|
| `-Q1: reaches beyond the mounting surface` | the device is not inside the plate |
| `-Q1: lies on -K1 (…)` | two devices overlap (the overlap size is given) |
| `-Q1: lies in <duct> (…)` | a device is in a cable duct |
| `-Q1: 3 mm from -K1, 5 mm needed` | closer to a neighbour or a duct than the **clearance** a device asks for; nothing is checked for a device with no `clearance_mm` |
| `-Q1: neither on a DIN rail nor with a drilling pattern` | nothing holds the device |
| `-Q1: lies on a DIN rail but cannot be mounted on one` / `screwed to the surface ("…") but lies on a DIN rail` | the mounting kind and the position disagree |
| `hole … cuts into a hole of …` | two round holes overlap (tapped holes counted at their nominal size) |
| a duct filled to the limit or above | see below |
| a wire without a usable cross-section | see below |

The clearance is read from the layout device's `clearance_mm`, else from the schematic device it stands for (`panel_of`, else the same label).

### Duct fill

The check also works out how full each cable duct is, from the schematic. The devices of one mounting surface that one potential joins are wired the shortest way through the ducts. Each wire takes the square of its **outer diameter** against the room inside the duct. The **Duct fill limit** field of the panel (**70 %** by default) sets when a duct is reported. It is a planning reserve, not a value from a standard.

The outer diameters are the nominal values printed in a published manufacturer data sheet for single-core wire, H05V-K 0.5 to 1 mm² and H07V-K 1.5 to 240 mm² (the source names the data sheet page). Only those sizes are used: **a wire with no cross-section, or one not in that table, stays in the wire list but is left out of the fill**, and the layout check warns about it. Nothing is guessed or interpolated. (Follow-up commit `1eef9b06d`.)

## 7. Exports: DXF and wire list

### Drilling patterns (DXF)

(PR [#2065](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2065)) **Export drilling patterns (DXF)...** asks whether to **Label each hole with what made it (layer LABEL)** and whether to write **Tapped holes as their core drill instead of the nominal size**, then asks for a folder (**Folder for the DXF files**). It writes **one DXF R12 file per mounting surface**, in millimetres from the surface's zero point. Two surfaces never share a file name: a name already used gets `_2`, `_3`, and so on. A message lists each file with its number of holes, or why it was not written.

| DXF layer | Content |
|---|---|
| `PLATE` | the outline of the surface |
| `DRILL_D<d>` | round holes, one layer per diameter |
| `THREAD_M<d>` | tapped holes, one layer per size (or the core drill, if ticked) |
| `CUTOUT` | rectangles and slots |
| `LABEL` | only with the label option: what made each hole (line breaks and control characters become spaces) |

### Wire list (CSV)

(PR [#2075](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2075)) **Export wire list (CSV)...** asks for a **Reserve at each end** (added at each end of a wire for its cut length) and a file. The columns, separated by semicolons: **Order**, **Wire**, **From**, **To**, **Cross-section mm²**, **Length mm** (device to device through the ducts), **Cut length mm** (with the reserve at each end, rounded up to 10 mm) and **Way** (`duct` or `no duct`).

![The Build cabinet layout window with every step done except Manufacturing](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/cabinet-layout-assistant.png)

## 8. The 3D view

(PR [#2077](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2077)) **Cabinet layout > 3D view...** shows the layout of the folio in 3D: mounting surfaces as plates of their size and sheet thickness with their holes; DIN rails and ducts as boxes of their width and height; devices as boxes of `width_mm` x `height_mm` x `depth_mm` (**60 mm** when no depth is given, and the window says so), standing on the DIN rail they are on. Several surfaces of one folio stand side by side. The view is drawn in software, so no OpenGL is needed.

| Control | Effect |
|---|---|
| drag | turn |
| right drag | move |
| wheel | zoom |
| click on a part | selects it on the folio |
| **Iso**, **Front**, **Top**, **Fit** | standard views |
| **Refresh** | read the folio again |
| **Export glTF...** | save the scene as one binary glTF 2.0 file (`.glb`, metres, y up, one node per body); refused with a message if the folio has no mounting surface |

![The 3D view of the example project: the plate with its ducts, a rail and the devices as boxes, with the note line below](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/cabinet-layout-3d-view.png)

### STEP models and Open CASCADE

**Cabinet layout > Assign STEP model...** gives the selected devices a STEP file you choose (`*.stp`, `*.step`). The path goes into the device information `step_file`, relative to the project file, in one undo step. If a selected device already has one you can **Choose another file...** or **Remove the model**. Nothing is searched, fetched or shipped.

Reading STEP files needs a QElectroTech built with **Open CASCADE 7.6 or later**. It is an optional dependency.

| Your build | What you see |
|---|---|
| With Open CASCADE | a device with a `step_file` is shown as that model, turned to fit the device's footprint on the layout (the model's own depth is used). A model that cannot be read is named in the note line under the view, and that device stays a box |
| **Without** Open CASCADE | **every device is a box, also those with a `step_file`**. The note line under the view says "Built without Open CASCADE: devices with a STEP model are shown as boxes." The path is still stored by **Assign STEP model...** and the glTF export holds boxes |

The build used to check this page had no Open CASCADE, so the boxes case is what was seen. The example project's models in `examples/cabinet_layout_3d/` need an Open CASCADE build to show.

## 9. Heat balance of the enclosure

(PR [#2076](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2076)) **Cabinet layout > Heat balance of the enclosure...** works out, for the enclosure of a mounting surface (the selected one, else the first of the folio), how warm it gets inside and what cooling or heating it needs. It is **a guide value for planning**, not the temperature-rise verification of IEC 61439-1 (the dialog says so too).

![The Heat balance dialog with 40 W, 10 W and 6 W typed in for three devices: the temperature rise, and the cooling needed with a filter fan and a heat exchanger size](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/cabinet-layout-heat-balance.png)

**What it takes in**

| Field | Default | Notes |
|---|---|---|
| **Installation** | single enclosure, free-standing | seven choices: single, first or last of a row, or middle of a row; each free-standing or against a wall; the last one with the top covered |
| **Width**, **Height**, **Depth** | estimated | not given: the surface plus 50 mm on every side, and the deepest device plus 100 mm, at least 300 mm deep; shown as "estimated: … mm" |
| **Heat transfer of the walls k** | 3.85 W/(m²·K) | from the surface resistances of EN ISO 6946; editable |
| **Highest ambient temperature** | 25 °C | |
| **Highest inside temperature allowed** | 35 °C | |
| **Lowest ambient temperature** | 5 °C | |
| **Lowest inside temperature allowed** | 5 °C | |
| **Simultaneity factor** | 1.00 | the share of the power loss there at the same time |
| **Further power loss** | 0 W | wiring, busbars, devices not on the layout |

The table lists every device with its **Power loss (W)** and where the value comes from (**From**: `layout`, `symbol`, or the schematic device). Type a value to set it; it is kept by the device on the layout as `power_loss_w`, **0 W included**. Clear the cell to take the symbol's or the schematic's value again. Terminal strips are left out.

**What it works out** (shown live in the dialog)

- **Power loss counted P**: the sum of the devices times the simultaneity factor, plus the further power loss.
- **Effective surface A<sub>e</sub>**: each face times its surface factor b from IEC/TR 60890 (top 1.4 exposed or 0.7 covered, sides, front and back 0.9 exposed or 0.5 against a wall or neighbour, floor not counted), depending on the installation.
- **Heat through the walls k·A<sub>e</sub>** in W/K and the **Temperature rise without cooling** and **Inside without cooling**.
- If the inside would get too warm: **Cooling needed**, in W, and what covers it: a **filter fan** in m³/h (dry air, constants of ISO 2533) or an **air/air heat exchanger** in W/K. If the outside air is not cooler than allowed inside, it says a fan or heat exchanger cannot do it.
- **Heating needed**: what to bring in to keep the lowest inside temperature at the lowest ambient, with the devices off.

OK stores the conditions with the mounting surface, in one undo step, and only when they differ from the defaults (so an untouched project is saved unchanged). Cancel changes nothing.

## 10. Element informations the feature reads

Set them in the element's **Information** tab (custom informations) or in its definition. The number may use a decimal comma.

| Information | Unit | Used by |
|---|---|---|
| `width_mm`, `height_mm` | mm | the size of a device on the layout; without both, the device is not placed |
| `depth_mm` | mm | the 3D view (60 mm when missing) and the depth estimate of the heat balance |
| `clearance_mm` | mm | the layout check: the free space the data sheet asks for around the device; nothing is checked without it |
| `power_loss_w` | W | the heat balance, on the layout device, its symbol or the schematic device |
| `step_file` | path | the STEP model of the 3D view; set by **Assign STEP model...**, relative to the project |
| `mount_variant` | text | which drilling pattern of the symbol is used |
| `panel_of` | label | written on a placed device: the schematic device it stands for |

## 11. Scripts

The scripting API has the same steps (see [scripting](scripting)): `qet.addPanelSurface`, `qet.addPanelGrid`, `qet.placePanelDevices`, `qet.placePanelTerminalStrip`, `qet.setShapePanel`, `qet.shapePanel`, `qet.panelReport` (JSON), `qet.exportPanelDxf`, `qet.panelCheck`, `qet.panelWiring`, `qet.exportPanelWireList` and `qet.exportPanel3D(folio, path)`.

## 12. Limitations

- Everything is flat except the 3D view and the glTF export, which are generated from the 2D layout; the 3D view cannot be edited.
- STEP models need an Open CASCADE build (7.6 or later); without it devices are boxes.
- Duct fill counts single-core wire of the listed cross-sections only; other wires are left out of the fill (and flagged).
- Hole checks treat round holes only; a device with no `clearance_mm` is not checked for space.
- The heat balance assumes even power loss, mixed air inside and sea level, and ignores the floor. It is a planning value only.
- The drilling view is not saved.
- Devices come one per label (one per device with the link of section 4b on); a device without `width_mm` and `height_mm` is not placed.
- The link of section 4b works only for a device placed once, replaces a drawing only by one already in the project, and resizes only footprints without terminals. It is off until the setting is ticked, and a footprint placed while it was off has no uuid link.

## See also

[Preferences](preferences) · [Terminal strips](terminal_strips) · [DXF import & export](dxf) · [Scripting](scripting) · [Drawing to scale](drawing_to_scale)

> Checked against upstream master `98d04e2a9` (build-fast of that tree) on 2026-12-14: section 4b is read from `sources/panel/panelfootprint.cpp`, `panelbuilder.cpp` and the settings page; the setting's place and its default (off) were seen in the program, and the link itself was not run by hand. Earlier sections: checked against build `7d5728e20` on 2026-12-05 (by hand: in the example project `cabinet_layout_3d.qet` I opened the Cabinet layout menu, the Build cabinet layout window, Layout check (with a device pushed onto its neighbour, then undone), the 3D view (no Open CASCADE in this build) and the Heat balance dialog with power loss values typed in. Not run by hand: inserting parts, placing devices, the DXF and wire list exports, Assign STEP model, glTF export and any STEP model display. These are taken from the program source).

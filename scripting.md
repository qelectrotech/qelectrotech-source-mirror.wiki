# JavaScript Scripting

Read a project's model, export it, and edit its geometry from a script —
headless for CI, or interactively against the diagram you have open.

---

## Why this exists, and why JavaScript

[Issue #162](https://github.com/qelectrotech/qelectrotech-source-mirror/issues/162)
asked for scripted automation: export derived files (PDF, BOM, cable lists)
after every revision, and drive that from CI. The headless export flags (see
**[CLI Reference](cli_reference)**) already covered the fixed, one-shot cases.
This covers the rest: loops, conditionals, reading the model to decide what to
do next, and — new in this PR — editing the diagram itself.

The engine is Qt's own **QJSEngine**, not an embedded Python interpreter.
That was a deliberate choice, not the obvious one:

- **No new toolchain to package.** QJSEngine ships in the `Qml` module of
  every Qt SDK QET already targets. Nothing new to install on Windows/macOS
  packaging, no interpreter version to pin, no GIL.
- **The core classes reflect into scripts almost for free**, since they are
  already `QObject`s — no hand-written binding layer to maintain.
- **It is optional at build time**, probed the same non-fatal way `QtPdf`
  already is. A QET build without the `Qml` module compiles identically;
  scripting is simply absent.

---

## Two ways to run a script

**Scripting is off until you switch it on.** A script runs with your rights:
it can read and change the project and write files. Tick *Allow running JavaScript scripts* in
**Configure QElectroTech > General > Projects**, or, for a run with nobody to tick a box (CI, a batch job), set the
environment variable `QET_ENABLE_SCRIPTING=1`. With neither, running a script
from the editor first asks whether to turn scripting on, and `--run` stops
with exit code `3` and says how to turn it on.

### Headless — `--run`

```bash
qelectrotech --run script.js project.qet
```

Opens the project, runs the script, exits. Exit codes match the rest of the
CLI: `0` success, `1` the script threw or the project failed to open, `2`
called wrongly (missing arguments, file not found), `3` scripting is off.

```bash
#!/bin/bash
set -e
qelectrotech --run export_after_revision.js "$1"
```

### Interactive — "Run Script..."

**Project → Scripts → Run a script...** opens a file picker (filtered to `*.js`) and runs the chosen script
against the *currently open* project. Useful for one-off macros you don't want
to wire into CI. The same menu holds stored scripts with their own button,
icon and shortcut — see **[Script buttons](script_buttons)**. A run from the editor is
**one undo step**, named *Script : &lt;name&gt;*, so one Ctrl+Z undoes the whole
script ([PR #1219](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1219)); headless `--run` keeps one step per call.

---

## What a script can do

Every script sees one global, `qet`. Four groups of capability, each with a
different scope — read the boundary of each before assuming more:

### Read the model

```js
qet.projectTitle()             // -> "My Panel"
qet.filePath()                 // -> "/path/to/project.qet"
qet.folioCount()                // -> 3
qet.folioTitle(0)               // -> "Power"
qet.elementCount(folioIndex)    // -> 42
qet.conductorCount(folioIndex)  // -> 58
```

Same numbers `--info` reports, available programmatically instead of parsed
from JSON.

### Export and save

Thin wrappers around the same `--export-*` machinery documented in
**[CLI Reference](cli_reference)** — same logic, same output, called from a
script instead of a flag:

```js
qet.exportPdf(output, showTerminals = false)
qet.exportPng(outDir, showTerminals = false)
qet.exportSvg(outDir, showTerminals = false)
qet.exportDxf(outDir, showTerminals = false)
qet.exportCables(output)
qet.exportWires(output)
qet.exportBom(output, noSlaves = false, noJunctions = false)
qet.exportWiring(output)
qet.exportNets(output)
qet.exportLinks(output)
qet.exportInfo(output)                       // output may be "" for stdout
qet.exportCableList(output)
qet.exportTerminalList(output)
qet.exportQuery(sql, output)
qet.setTitleBlock(output, ["revision=B", "date=today"])
qet.save(output)                             // output may be "" to save in place
```

All return `true`/`false`.

`exportCableList()` is the exception to the next paragraph: it writes the
cable list (every cable of the project, every column) as CSV from the project
**in memory**, the same file the cable list's own CSV export writes, so it does
see a script's unsaved edits. There is no command-line flag for it.

`exportTerminalList()` and `exportQuery()` are in the same group: they too
write from the project **in memory**, so they see unsaved edits, and neither
has a command-line flag.

* **`qet.exportTerminalList(output)`** writes the terminal list as CSV, the
  same file **Project → Export the terminal list to CSV format** writes when
  you leave its columns and options at their defaults: every column, the
  header line, the rows ordered by label (not in plan order). See
  [Reports and lists](reports_and_lists#the-terminal-list). It returns `false`
  (and logs the reason) when there is no project or the file cannot be written.
* **`qet.exportQuery(sql, output)`** writes the rows of a database query as CSV.
  The SQL goes through the same read-only check as `qet.query()`: anything that
  is not a single `SELECT` (or `WITH ... SELECT`) is refused and **no file is
  written**; `qet.queryError()` says why. See
  [the project database](project_database) for the tables and views.

Both write the CSV the way every other CSV export of the program does: UTF-8
with a byte-order mark, `;` between fields, every field in double quotes. The
file is written whole or not at all. `exportQuery()` starts the file with one
line of column names, in the order the query names them, so an empty result is a
file with that line and no rows. A query that returns more than **100000 rows**
writes **no file** (unlike `qet.query()`, which returns the first 100000 and
sets `queryError()`): a cut list under a complete-looking name is worse than
none, so add a `LIMIT` or a `WHERE`.

```js
qet.exportQuery("SELECT label, manufacturer_reference FROM element_nomenclature_view "
              + "ORDER BY label", "parts.csv")
    || qet.log("export failed: " + qet.queryError());
```

**Important, and worth reading twice:** every export method above re-opens
the project fresh from its file on disk. **They never see edits a script made
with the methods in the next section** — only `save()` writes the project's
live, in-memory state. Editing then exporting means calling `save()` first:

```js
qet.addElement(0, "embed://…/relay.elmt", 100, 100);
qet.save("");                    // write the edit to disk
qet.exportPdf("out.pdf");        // now this sees it
```

### Edit geometry, with real undo

```js
qet.addElement(folioIndex, locationPath, x, y)   // -> uuid string, or "" on failure
qet.setElementPosition(folioIndex, elementUuid, x, y)
qet.moveElement(folioIndex, elementUuid, dx, dy)
qet.deleteElement(folioIndex, elementUuid)
qet.mirrorElement(folioIndex, elementUuid, vertical = false)
qet.elementMirror(folioIndex, elementUuid)   // -> "horizontal", "vertical", "both" or ""

qet.undo()      // -> false if the stack is empty
qet.redo()
qet.canUndo()
qet.canRedo()
```

These go through the exact same undo commands the GUI itself uses
(`AddGraphicsObjectCommand`, `QPropertyUndoCommand`, `DeleteQGraphicsItemCommand`).
**Ctrl+Z in the editor undoes a script's edits exactly as it would the
equivalent manual ones** — they are, mechanically, the same commands on the
same stack, not a side channel.

One consequence worth knowing before it surprises you: Qt's undo stack merges
consecutive commands on the same object and property when their label also
matches. `setElementPosition()` and `moveElement()` on the same element
produce the same label, so calling them back-to-back **collapses into one
undo step** — the same way dragging an item repeatedly does, not one step per
call.

`locationPath` is an element collection path — `embed://…` for something
already embedded in this project, `common://…` / `custom://…` for the shared
collections. Same paths you see in a `.qet` file's `<element type="…">`
attribute.

`mirrorElement()` mirrors a symbol in place, left and right swapped, as the
editor's horizontal mirror does on a selection; with `vertical` set to `true`
top and bottom are swapped instead. Mirroring twice the same way puts it back,
and each call is one undo step. `elementMirror()` reads what is saved in the
project: `""` when the symbol is not mirrored (or not found). On a turned
symbol, a horizontal mirror of the sheet is a vertical mirror of the symbol,
so read the result back rather than assuming it.

`deleteElement()` removes the symbol **and the wires on its terminals**, in
one undo step, as the Delete key does. (Before
[PR #1270](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1270),
merged 2026-10-03, the wires stayed in the project, attached to nothing.) It
refuses to remove an element with a non-deletable terminal (a linked
master/slave, for instance) — same rule the Delete key follows.

### Find a wire by its uuid

The conductor calls name a wire by one of its ends — an element uuid and a
terminal index — which cannot tell apart two wires meeting at one terminal.
A wire's uuid names it for good:

```js
qet.conductorUuids(folioIndex)        // -> ["{…}", "{…}", …], same order as qet.conductors()
qet.conductorEnds(folioIndex, uuid)   // -> ["{element uuid} terminal 0", "{element uuid} terminal 2"]
                                      //    or [] if the folio has no such wire
```

Each end comes back in the form `qet.conductors()` prints and the conductor
calls take, so a script can go from a uuid to a call:

```js
var ends = qet.conductorEnds(0, uuid);
var e = ends[0].split(" terminal ");
qet.setConductorProperty(0, e[0], parseInt(e[1], 10), "num", "W12");
```

Or skip the ends and name the wire by its uuid directly:

```js
qet.conductorPropertyByUuid(folioIndex, uuid, "function")              // -> the value, or "" if not found
qet.setConductorPropertyByUuid(folioIndex, uuid, "function", "PE")     // -> true/false, one undo step
```

They take the same property names as `conductorProperty()` and
`setConductorProperty()`; an unknown name or a value the property refuses is
logged and returns `false`, and the log lists the names it accepts. On a wire
numbered by a formula (`formula` not empty), setting `num` returns `true` but
the formula gives the wire its number again, as with `setConductorProperty()`:
change the formula, or clear it, to set a number by hand.

Wires in a project saved by an older QElectroTech get a uuid worked out from
what they connect when the project opens, the same every time, and saved
from the next save on (see [the project database](project_database),
section 4).

### Find a terminal by its uuid

`qet.addConductor()` and the conductor calls take a terminal as an element
uuid and a terminal **index**. The index is the terminal's place in a list
sorted top to bottom, then left to right — not the order the symbol file
lists them in, and undefined between two terminals at the same point.
`qet.elementTerminals()` shows that numbering, and ends each line with the
terminal's uuid:

```js
qet.elementTerminals(0, elementUuid)
// -> ["0: A1 (1 conductor(s)) {5c1e…}", "1: A2 (0 conductor(s)) {9d04…}"]
qet.terminalIndex(0, elementUuid, "{9d04…}")   // -> 1, or -1 if not found
```

A terminal's uuid comes from its symbol, so every placed copy of one symbol
has the same ones: it names a terminal only together with its element. Hold
the uuid, and turn it into the index when calling:

```js
var a2 = qet.terminalIndex(0, coil, "{9d04…}");
qet.addConductor(0, coil, a2, lamp, qet.terminalIndex(0, lamp, "{77aa…}"));
```

`qet_element_info` in the [MCP server](mcp_server) lists the uuids of a
symbol file's terminals. Every terminal of an opened project has one (see
[the project database](project_database), section 4).

### Find a sheet, text, shape, picture, table or symbol text by its uuid

Most calls name things by **position**: sheet 2, text 0, table 1. Positions
shift when something before them is added or removed, so a script that deletes
table 0 and then moves "table 1" moves the wrong one. Hold the uuid instead,
and turn it into the current position when you need it:

```js
qet.folioUuid(index)                           // -> "{…}", or ""
qet.folioIndex(uuid)                           // -> current index, or -1

qet.textIndex(folioIndex, uuid)                // a free text, in qet.texts(folioIndex)
qet.shapeIndex(folioIndex, uuid)               // a shape, in qet.shapes(folioIndex)
qet.imageIndex(folioIndex, uuid)               // a picture, in qet.images(folioIndex)
qet.tableIndex(folioIndex, uuid)               // a table, in qet.tables(folioIndex)
qet.elementTextIndex(folioIndex, elementUuid, textUuid)
                                               // a symbol's text field, in qet.elementTexts(folioIndex, elementUuid)
```

Each returns `-1` when there is no such item.

- **Symbol text fields take the symbol too**, because copies of a symbol keep
  their fields' uuids — in `2612_ats_singlephase.qet` one field uuid appears
  on 20 copies.
- **Older files work too.** Most shipped examples save no sheet uuid; a sheet
  gets one on load, the same on every load, written on the next save.

Since [PR #1098](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1098) (tables, symbol text fields) and
[PR #1114](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1114) (sheets), both merged 2026-09-28. The
[MCP server](mcp_server)'s `qet_items` lists every drawn item with its uuid.

### A sheet's wire defaults

```js
qet.setConductorDefault(folioIndex, property, value)   // -> false if refused
qet.conductorDefault(folioIndex, property)             // -> "" if unknown
```

The defaults in *Sheet properties*: what wires drawn
later on the sheet start from, and the sheet-wide option
*Activate the option text by potential*, named `onetextperfolio`
(`"true"` / `"false"`). The other property names are the ones
`setConductorProperty()` takes. A `folioIndex` of `-1` means the project's
defaults, which each sheet added later copies.

```js
for (var i = 0; i < qet.folioCount(); i++)
    qet.setConductorDefault(i, "onetextperfolio", "true");   // one number per potential
qet.setConductorDefault(-1, "onetextperfolio", "true");      // and on folios added later
```

Changing `onetextperfolio` shows or hides the wire numbers at once, so an
export later in the same script draws them right. There is no undo for
these, the same as in the dialogs.

### Rename a plant or a location

Does what **Project → Plants and locations → Rename plant / Rename location**
does (see [Plants and locations](plants_and_locations)): the new name goes into
every folio title block, structure box, symbol, the defaults for new folios and
the wire counters, as one undo step.

```js
qet.renamePlant(plant, newName, merge, counters)         // -> true, or false with the reason in the log
qet.renameLocation(plant, location, newName, merge)      // -> true, or false with the reason in the log
```

A script cannot answer the screen's questions, so it states the answers:

| Argument | Meaning |
|---|---|
| `merge` | `true` lets `newName` be a name that already exists, the two becoming one. `false` refuses, where the screen would ask |
| `counters` | `renamePlant` only. When both plants have wire counters: `"higher"` (the higher number of each), `"new"` or `"old"`. Any other value is refused |

Read the places first with `qet.query("SELECT * FROM qet_locations")`.

Added in #1986.

### Terminal strips

(PR [#2050](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2050))

A script can build a terminal strip (`addTerminalStrip`, `addTerminalToStrip`, `groupTerminals`, `bridgeTerminals`, `sortTerminalStrip`) and now also finish managing it. Each call below pushes the undo step the terminal strip editor pushes for the same action, so **Edit → Undo** takes it back (see [Terminal strips](terminal_strips)). A strip is named by its index in `qet.terminalStrips()`, a terminal by its index in `qet.stripRealTerminals(strip)`. A call that cannot be done returns `false` (or an empty value) and says why in the log.

| Call | Does |
|---|---|
| `qet.terminalStripProperty(strip, property)` | reads `installation`, `location`, `name`, `comment` or `description` |
| `qet.setTerminalStripProperty(strip, property, value)` | sets one of those. Giving the value a strip already has succeeds and changes nothing |
| `qet.removeTerminalFromStrip(strip, terminal)` | makes the terminal free again, like moving it to *Independent terminals* in the editor. The terminals grouped with it on the same position leave with it, so ungroup first to take out only one. Refused for a spare terminal, and for a bridged terminal (call `unbridgeTerminals` first, since undo could not put the bridge back) |
| `qet.stripTerminals(strip)` | one object per terminal, in the same order as `stripRealTerminals` (which is unchanged, so a script that parses its text keeps working). Fields: `index`, `element` (uuid, empty for a spare), `spare`, `label`, `position`, `terminalsAtPosition`, `level`, `type`, `function`, `bridge` (the bridge's uuid, empty when none) and `automaticBridge` (true when the bridge comes from the drawing, which the strip cannot remove) |
| `qet.setStripTerminalProperty(strip, terminal, property, value)` | sets `type` (`generic`, `fuse`, `sectional`, `diode`, `ground`, `antiparallel_diodes`, `resistor`, `varistor`, `test_socket`, `diode_reversed`) or `function` (`generic`, `phase`, `neutral`). An unknown word is refused |
| `qet.ungroupTerminals(strip, [terminals])` | gives each terminal a position of its own again. Refused when none of them is grouped |
| `qet.unbridgeTerminals(strip, [terminals])` | takes terminals off their bridge. Refused unless they are on one bridge made in the strip, next to each other, at an end of it |
| `qet.addTerminalStripDrawing(folio, strip, x, y [, style])` | draws the strip on a sheet with its top left corner at `x, y`, as *Add a terminal plan* does. The optional `style` is `schematic` (the default), `realistic_push_in` or `realistic_screw`; any other name is refused and logged. The whole strip is drawn: a script does not place the parts of a strip broken at placement |
| `qet.terminalStripDrawings(folio)` | the terminal plans on a sheet, top to bottom then left to right, one line each: `index: 'name' at (x, y), style`. The index is the one `setTerminalStripDrawingStyle` takes |
| `qet.setTerminalStripDrawingStyle(folio, index, style)` | changes the style of a plan on the sheet, in one undo step, as the right-click **Drawing style** menu does. True when the plan has the style afterwards, also when it had it already. False for an unknown style or index, and for one part of a strip broken at placement (place it again to change its style) |
| `qet.stripBridges(strip)` | the bridges of a strip, one object each: `uuid`, `color` (`#rrggbb`), `track` (1 to 4), `automatic` (true when the bridge comes from the drawing, so it cannot be edited in the strip) and `elements` (the uuids of the terminal symbols it joins). A terminal that two bridges share is in both |
| `qet.addStripPlanBridge(strip, [terminals], color, track)` | adds a separate bridge on the given track, as **Create a bridge...** does, in one undo step. It returns the new bridge's uuid, or an empty string when the colour is not valid, fewer than two terminals are given, a terminal index is not a whole number, or the track is not free across the terminals (see [Two bridges at one terminal](terminal_strips#two-bridges-at-one-terminal)). It never asks the wire number question that the dialog asks when bridges join the circuit |
| `qet.terminalStripLayoutProperties()` | the plan's default layout: `font_pixel_size` and `terminal_width` (the width of the first level's terminal rectangle) |
| `qet.setTerminalStripLayoutProperty(property, value)` | sets `font_pixel_size` (a whole number up to 99) or `terminal_width` (a number up to 1000; every level's terminal rectangle gets it), in one undo step. A value that is not a positive number, or an unknown property, returns false |

```js
// strip_tidy.js: rename the first strip, mark its first terminal as a fuse, draw it on sheet 0
qet.setTerminalStripProperty(0, "name", "X1");
qet.setStripTerminalProperty(0, 0, "type", "fuse");
var list = qet.stripTerminals(0);
for (var i = 0; i < list.length; i++)
    qet.log(list[i].label + " type=" + list[i].type + " bridged=" + (list[i].bridge !== ""));
qet.addTerminalStripDrawing(0, 0, 100, 100);
qet.save("");
```

```bash
QET_ENABLE_SCRIPTING=1 qelectrotech --run strip_tidy.js panel.qet
```

The same operations are not yet tools of the [MCP server](mcp_server).

Added in #2050.

### Cables

(PR [#2112](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2112); drawing a cable from a script began in [Wiring tools](wiring_tools#4-a-cable-across-wires-from-a-script))

A cable is named by the uuid `qet.addCable` or `qet.cables()` gives. Every call
below is one undo step and returns `false` or an empty value, with the reason in
the log, when it cannot be done.

| Call | Does |
|---|---|
| `qet.cableProperties(cable)` | an object with the cable's fields: `designation`, `type`, `manufacturer`, `article_number`, `manufacturer_reference` (the **Order number** of the cable's properties), `machine_manufacturer_reference` (the **Internal number**), `supplier`, `comment`, `installation`, `location`, `length`, `show_designation`, `show_type`, `show_installation`, `show_location`, `show_length`, `text_offset_x`, `text_offset_y`, `core_offset_x`, `core_offset_y`, and the text formats `font.<text>` and `alignment.<text>` where `<text>` is `designation`, `type`, `installation`, `location` or `length`; the core colours have `font.cores` only. Offsets are in sheet units, an alignment is `left`, `center`, `right` or `default`. An unknown cable gives an empty object |
| `qet.setCableProperty(cable, property, value)` | sets one of those fields, through the undo command the cable's properties dialog uses. `show_*` takes `"true"` or `"false"`, offsets a number, `font.*` a font description (empty = the default). An empty `designation`, an unknown property or a value that does not parse returns false and changes nothing. Setting `type` changes the text only, not the cores or their assignments |
| `qet.cableParts(cable)` | the sections of the cable: `uuid`, `diagram` (the sheet's uuid), `x1`, `y1`, `x2`, `y2` |
| `qet.addCablePart(folio, cable, [cores], x1, y1, x2, y2 [, [wires]])` | draws **another section** of an existing cable on a sheet. It returns the new section's uuid |
| `qet.addCable(folio, designation, type, colors, length, x1, y1, x2, y2 [, [wires]])` | as in [Wiring tools](wiring_tools#4-a-cable-across-wires-from-a-script), with the optional last argument |

The optional list of wire uuids (`[wires]`) chooses which of the wires the line
crosses take part. Each wire named must be crossed and named only once; the
others are left alone. Without it, every wire crossed is taken, as before. The
cores of a section follow the order of the selected wires **along the line**.

For `addCablePart`, `[cores]` holds the zero-based number of the core for each
selected wire, in that same order. Give a core only once, and one the cable does
not already use; a wire that already belongs to a cable is refused. With both
`[cores]` and `[wires]` omitted or empty the section is an **unassigned
continuation**, a line with no core on it, for a cable that carries on over a
second sheet.

```js
// a two-core cable across wires 1701 and 1702 on sheet 16: the first section takes
// only the wire the first uuid names, a second section on the same sheet the other
var w1 = "{d1339271-92a0-5014-af05-4d26c1abaef0}", w2 = "{a7f10de3-611f-5ccc-8cb4-712753cc42d3}";
var cable = qet.addCable(16, "W9", "LIYCY 2x0,75", ["br", "wh"], "5 m", 140, 480, 300, 480, [w1]);
qet.setCableProperty(cable, "manufacturer", "Example Cables Ltd");
qet.setCableProperty(cable, "manufacturer_reference", "EC-2075");
qet.addCablePart(16, cable, [1], 140, 300, 300, 300, [w2]);   // core 1 on the other wire
qet.log(JSON.stringify(qet.cableParts(cable)));
```

### A sheet's title block fields

`qet.folioProperty(folio, property)` and `qet.setFolioProperty(folio, property,
value)` read and set one field of a sheet's title block: `title`, `author`,
`filename`, `plant`, `locmach`, `indexrev`, `folio` and `template`. Not
`version`, which QElectroTech rewrites on every save. Each set is the undo step
the title block dialog uses, so one **Ctrl+Z** takes it back.

PR [#2140](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2140)
adds **`date`**. A date is a value and a mode (a fixed date, or the current
date), so it takes the words the project file writes:

| Value | Sets |
|---|---|
| `yyyyMMdd`, for example `20261214` (the ISO form `2026-12-14` is accepted too) | a fixed date |
| `today` | a fixed date, today's, worked out now |
| `now` | the mode **use the current date**: the title block shows the day the project is opened or printed |
| `null` (or an empty string) | no date |

Reading `date` gives `yyyyMMdd`, `now` or `null`. Setting `today` therefore reads
back as today's `yyyyMMdd`, not as the word. Any other value logs a message and
returns false. Changing only the mode, fixed or current, with the same day, now
counts as a change: before, the mode was lost on its way through undo and the
change dropped as "no change", in the title block dialog too.

```js
for (var i = 0; i < qet.folioCount(); i++) qet.setFolioProperty(i, "date", "today");
qet.save("");
```

Before this a script could only stamp the file with `qet.setTitleBlock`, which
rewrites the file behind the open project.

### A table's query

`qet.tableQuery(folio, table)` returns the saved query of a table drawn from the
project database (empty for another kind of table), and
`qet.setTableQuery(folio, table, query)` replaces it, keeping the table's
position and format, in one undo step. The query goes through the same read-only
gateway as `qet.query`: one the gateway rejects, an empty one, or a table that is
not a database table returns false. `table` is the index `qet.tables(folio)`
shows.

### Where a symbol, a terminal or a wire is

```js
qet.elementGeometry(folioIndex, elementUuid)
// -> {x, y, rotation, left, top, right, bottom}
qet.terminalPosition(folioIndex, elementUuid, terminalIndex)
// -> {x, y, facing}   facing is "n", "e", "s" or "w"
qet.conductorPath(folioIndex, conductorUuid)
// -> [{x, y}, {x, y}, …]
```

All three return folio coordinates (the same pixels `setElementPosition()`
takes), and an empty result when there is no such item.

- **`elementGeometry()`**: `x`, `y` are the symbol's origin, what
  `setElementPosition()` sets. `left`/`top`/`right`/`bottom` are the box it
  covers on the sheet, rotation included. Use it to lay one symbol out next
  to another, or to check a move landed.
- **`terminalPosition()`**: the point where a wire meets the terminal, and
  which way the wire leaves, the symbol's rotation included. A wire between
  two terminals that face each other is **straight exactly when their `x`
  are equal** (terminals facing `n`/`s`) **or their `y` are equal**
  (`e`/`w`). So a script can line a symbol up before it draws the wire.
- **`conductorPath()`**: a wire's drawn path, by the wire's uuid (from
  `qet.conductorUuids()`). The first point is at the wire's first end
  (`conductorEnds()[0]`), the last at its second; the points between are its
  corners.

Example: put a second coil 40 px under a first one, its top terminal (A1,
index 0) in line with the first coil's bottom one (A2, index 1), so the wire
between them is straight:

```js
var f = qet.currentFolio();
var path = "common://10_electric/10_allpole/310_relays_contactors_contacts/01_coils/bobine3.elmt";
var k1 = qet.addElement(f, path, 200, 100);
var a = qet.terminalPosition(f, k1, 1);              // {x: 200, y: 120, facing: "s"}
var k2 = qet.addElement(f, path, 0, 0);
var b = qet.terminalPosition(f, k2, 0);              // facing "n"
qet.moveElement(f, k2, a.x - b.x, a.y + 40 - b.y);   // same x, 40 px lower
qet.addConductor(f, k1, 1, k2, 0);                   // a straight wire
```

Check which way a terminal faces before relying on it: some symbols have
both terminals on one side.

Added in [PR #1264](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1264)
(merged 2026-10-03). The [MCP server](mcp_server)'s `place_element` and
`align_terminal` operations do this for an assistant.

### A wire's path: segments, and routing around symbols

`addConductor()` draws a wire the way the editor does when you join two
terminals: two or three straight segments, which can run straight through
another symbol. These calls change the path of **one** wire, not the whole
potential:

```js
qet.conductorSegments(folioIndex, elementUuid, terminalIndex)
// -> ["0: (120,160)-(120,170) vertical static", "1: (120,170)-(300,170) horizontal movable", …]
qet.moveConductorSegment(folioIndex, elementUuid, terminalIndex, segmentIndex, dx, dy)

qet.routeConductor(folioIndex, elementUuid, terminalIndex)
qet.routeConductorBetween(folioIndex, elementUuidA, terminalIndexA,
                                      elementUuidB, terminalIndexB)
// -> "routed", "no-route", or "" if there is no such wire

qet.setConductorPathBetween(folioIndex, elementUuidA, terminalIndexA,
                                        elementUuidB, terminalIndexB, "x,y;x,y;…")
// -> "set", "kept", or "" if there is no such wire or a corner is not x,y

// the first three again, the wire named by its uuid (qet.conductorUuids(folioIndex))
qet.conductorSegmentsByUuid(folioIndex, conductorUuid)
qet.moveConductorSegmentByUuid(folioIndex, conductorUuid, segmentIndex, dx, dy)
qet.routeConductorByUuid(folioIndex, conductorUuid)

// a group of wires routed together, one undo step
qet.routeConductorsByUuid(folioIndex, [conductorUuid, conductorUuid, …])
// -> "routed", "no-route", or "" (see below)
```

The three `...ByUuid` calls do what `conductorSegments()`,
`moveConductorSegment()` and `routeConductor()` do (below), for the wire
`conductorUuid` from `qet.conductorUuids()`. Use them when a terminal carries
more than one wire, where a terminal index cannot say which. A wire that is not
found gives `[]`, `false` or `""` and a line in the log; the two that change the
wire also refuse a read-only project. `routeConductorByUuid()` answers
`"routed"` or `"no-route"` like `routeConductor()`.

- **`conductorSegments()`** lists the wire's segments. A `static` segment is
  the short one fixed to a terminal; it has no handle in the editor and cannot
  be moved.
- **`moveConductorSegment()`** moves one segment, like dragging its handle:
  only across its own direction, so `dx` moves a vertical segment and `dy` a
  horizontal one; the other value is ignored.
- **`routeConductor()`** redraws the wire so it goes **around** the symbols
  in its way, in horizontal and vertical runs on the 10 px grid, inside the
  sheet's frame. Every symbol's box counts as an obstacle (its texts do not),
  except a symbol drawn around one of the wire's own ends, such as a frame.
  Other wires are not obstacles, but the route avoids running along or
  across them where it can. The new path is one undo step and is saved with
  the project. When a symbol stands in front of a terminal with so little room
  that the usual margin of 2 px on each side leaves no way out, the route is
  tried again with no margin and steps out into the gap: a gap of 4 px or more
  between the two symbols' boxes routes, one under 4 px still gives
  `"no-route"`.
- **`routeConductorBetween()`** does the same for the wire joining two given
  terminals. Use it right after `addConductor()` onto a terminal that already
  has a wire: the other calls name a wire by one terminal, and refuse a
  terminal carrying two.
- **`routeConductorsByUuid()`** routes the wires listed **together**. Routed
  one at a time, the result depends on the order: three wires between two
  three-pole breakers can cross or run in three clean lanes depending on which
  goes first. The call plans the whole group, each wire seeing the ones routed
  before it in that order, and keeps the best order: the fewest crossings
  (of the wires with each other and with the other wires of the folio), then the fewest bends, then the shortest
  wire. Up to 4 wires it tries every order; from 5 to 12 it tries the order
  given, its reverse and 20 fixed shuffles (the same ones every time, so a
  call gives the same answer twice). All the paths are applied as one undo
  step, **Route a group of conductors**, and are saved with the project. Wires
  of the folio that are not in the list are obstacles as they are for
  `routeConductor()`. Answers:
  - `"routed"`: also for an empty list, which changes nothing;
  - `"no-route"`: no order of the wires could be routed, or the list has more
    than 12, or a route found was refused. Every wire keeps its path and the
    reason goes to the log;
  - `""`: a uuid is not a wire of that folio, a uuid is listed twice, or the
    project is read-only, with a line in the log. Nothing changes.
- **`"no-route"`** is not a failure: there was no way round, the wire keeps
  the path it had (still joining the right terminals), and the reason goes to
  the log.
- **`setConductorPathBetween()`** gives the wire joining two terminals the
  path you name instead of working one out: the corners as `"x,y;x,y"` in
  sheet coordinates, listed from terminal A's side. Pairs are separated by `;`
  or by a space, and a pair may be written `x, y`: `"760,520;740,520;740,580;760,580"`,
  `"760,520 740,520 740,580 760,580"` and `"760, 520; 740, 520; 740, 580; 760, 580"` are the same four corners. A first
  or last point that lies on a terminal itself is taken once. A corner that is
  not two numbers makes the call return `""` and the log says what it expected. The result is the path a
  hand drag would leave, one undo step, saved with the project. A corner within
  one unit of the previous point's x or y is put exactly on it, so rounded
  coordinates still give straight runs. `"kept"` is not a failure either: the
  corners did not make horizontal and vertical segments from one terminal to
  the other, so the wire keeps its path. The importers use it to draw a wire
  where the source drawing had it.

Route **after** everything is placed: moving a symbol later stretches the
routed path, it does not route it again.

```js
var f = qet.currentFolio();
qet.addConductor(f, k1, 0, k2, 1);
var r = qet.routeConductorBetween(f, k1, 0, k2, 1);
if (r !== "routed") qet.log("left as drawn: " + r);
```

Added in [PR #1245](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1245),
with fixes in [#1256](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1256)
and [#1258](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1258)
(all merged 2026-10-02).
`routeConductorsByUuid()` and the retry in a narrow gap in front of a terminal were
added in [#2195](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2195),
[#2197](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2197) and
[#2199](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2199)
(merged 2026-12-16 to 2026-12-18). The assistant side is in
[MCP server](mcp_server#route-a-group-of-wires-together).

### The sheet's frame, and paper sizes

The frame round a sheet is a grid of columns and rows (the
*Sheet properties*, *Sheet properties*, dialog sets it):

```js
qet.folioBorder(folioIndex, property)          // -> the value as text
qet.setFolioBorder(folioIndex, property, value) // one undo step
qet.folioPresets()                              // -> ["a0-portrait", "a0-landscape", …]
```

| Property | Value |
|---|---|
| `columns`, `rows` | how many, 1 to 99 |
| `column-width`, `row-height` | size in pixels, 1 to 1000 |
| `display-columns`, `display-rows` | `"true"` / `"false"`: show the headers |
| `preset` | *write only*: a sheet of paper, such as `"a3-landscape"` |
| `width`, `height` | *read only*: the frame and title block together, in pixels |

`preset` takes `a0` to `a5`, `letter`, `legal`, `tabloid` or `ledger` (the
same 11 × 17 in sheet), each followed by `-portrait` or `-landscape`. It
chooses whole-number column and row counts and sizes that fill that sheet
without going over it, allowing for the title block, and keeps the cells as
close to their current size as it can. A PDF export of the sheet then comes
out on that paper size.

```js
for (var i = 0; i < qet.folioCount(); i++)
    qet.setFolioBorder(i, "preset", "a3-landscape");
qet.log(qet.folioBorder(0, "width") + " x " + qet.folioBorder(0, "height"));
```

Added in [PR #1250](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1250)
(merged 2026-10-02).

### House style

```js
qet.houseStyle()          // -> the text, or "" if none was set
qet.setHouseStyle(text)   // always true
```

Your own drawing rules, written once in plain words: grid, which way the
circuit flows, how wires are routed, where tags go. QElectroTech keeps the
text in its settings, the same for every project, and every AI assistant that
connects reads it (see [Connecting an AI assistant](ai_assistants#your-house-style)).
QElectroTech itself does nothing else with it.

Added in [PR #1315](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1315)
(merged 2026-10-05).

### Navigate and message

```js
qet.selectElement(elementUuid)   // scene state; works headless, no view needed
qet.deselectAll(folioIndex)
qet.zoomFit()                    // -> false headless (no view to act on)
qet.zoomToContent()
qet.zoomReset()
qet.showMessage("Done.")         // a modal info box; safe headless (auto-dismissed)
```

**Deliberately not here:** triggering an arbitrary menu action by name. A
script that could invoke any `QAction` could just as easily open a modal
dialog with nobody there to dismiss it — a real, previously-hit hang class in
this codebase (see the discussion on
[#882](https://github.com/qelectrotech/qelectrotech-source-mirror/issues/882)).
Every method above is either non-blocking by construction, or — for
`showMessage` — safe under QET's existing non-interactive mode, which is
already on for the whole process before any headless script runs.

### Which sheet is on screen, and what calls exist

```js
var f = qet.currentFolio()   // index of the sheet on screen; 0 headless; -1 if the project has none
qet.apiSignatures()          // every call this build offers, with its arguments
```

`currentFolio()` lets a script act where the user is looking, which a
[script button](script_buttons) needs. `apiSignatures()` comes from the
running build itself, so a list made from it (as the MCP server's
`qet_script_api` does) cannot drift from what the build really has.

### Logging

```js
qet.log("anything you want in stderr")
```

A script has no console of its own; this is how you see output, including
under `--run`.

---

## Every call, at a glance

The sections above explain the calls most scripts need. This is the whole
list in current development builds, by what they act on. For the arguments of
any of them, run `qet.log(qet.apiSignatures().join("\n"))`: the list comes
from your own build, so it is always right for it.

| Acts on | Calls |
|---|---|
| the project and its sheets | `projectTitle`, `setProjectTitle`, `filePath`, `folioCount`, `currentFolio`, `folioTitle`, `setFolioTitle`, `folioUuid`, `folioIndex`, `addFolio`, `insertFolio`, `removeFolio`, `folioProperty`, `setFolioProperty`, `folioBorder`, `setFolioBorder`, `folioPresets`, `titleBlockTemplates`, `embedTitleBlockTemplate` |
| export and save | `exportPdf`, `exportPng`, `exportSvg`, `exportDxf`, `exportCables`, `exportWires`, `exportBom`, `exportWiring`, `exportNets`, `exportLinks`, `exportInfo`, `exportCableList`, `exportTerminalList`, `exportQuery`, `setTitleBlock`, `save`, `saveFromDatabase` |
| symbols | `elementCount`, `elementUuids`, `elementName`, `addElement`, `setElementPosition`, `moveElement`, `rotateElement`, `mirrorElement`, `elementMirror`, `deleteElement`, `duplicateElements`, `elementGeometry`, `elementInfo`, `setElementInfo`, `elementLabel`, `setElementLabel` |
| terminals | `elementTerminals`, `terminalIndex`, `terminalPosition` |
| a symbol's text fields | `elementTexts`, `elementTextIndex`, `addElementText`, `elementTextProperty`, `setElementTextProperty`, `elementTextGeometry`, `deleteElementText` |
| wires | `conductorCount`, `conductors`, `conductorUuids`, `conductorEnds`, `addConductor`, `deleteConductor`, `conductorProperty`, `setConductorProperty`, `conductorPropertyByUuid`, `setConductorPropertyByUuid`, `conductorDefault`, `setConductorDefault` |
| a wire's path | `conductorPath`, `conductorSegments`, `moveConductorSegment`, `routeConductor`, `routeConductorBetween`, `setConductorPathBetween`, `conductorSegmentsByUuid`, `moveConductorSegmentByUuid`, `routeConductorByUuid`, `routeConductorsByUuid` |
| cross-references and PLC | `elementLinkType`, `linkedElements`, `linkElements`, `unlinkElement`, `elementLinkGroupIndex`, `plcIOs`, `addPlcIO`, `setPlcIO`, `removePlcIO` |
| free texts | `texts`, `textIndex`, `addText`, `textContent`, `setTextContent`, `setTextColor`, `setTextRotation`, `deleteText` |
| shapes | `shapes`, `shapeIndex`, `addShape`, `shapeProperty`, `setShapeProperty`, `deleteShape`, `addPolygon`, `shapePolygon`, `setShapePolygon`, `addPath`, `shapePathNodes`, `setShapePathNodes`, `setShapeClosed` |
| pictures | `images`, `imageIndex`, `addImage`, `addPdfPage`, `setImageScale`, `setImageRotation`, `cropImage`, `imageCrop`, `deleteImage` |
| tables on a sheet | `tables(folioIndex)`, `tableIndex`, `addTable`, `tableQuery`, `setTableQuery`, `setTablePosition`, `deleteTable` |
| cables | `addCable`, `cables`, `cableProperties`, `setCableProperty`, `cableParts`, `addCablePart` |
| terminal strips | `terminalStrips`, `addTerminalStrip`, `removeTerminalStrip`, `addTerminalToStrip`, `removeTerminalFromStrip`, `stripRealTerminals`, `stripTerminals`, `terminalStripProperty`, `setTerminalStripProperty`, `setStripTerminalProperty`, `groupTerminals`, `ungroupTerminals`, `bridgeTerminals`, `unbridgeTerminals`, `sortTerminalStrip`, `stripBridges`, `addStripPlanBridge`, `terminalStripLayoutProperties`, `setTerminalStripLayoutProperty`, `addTerminalStripDrawing`, `terminalStripDrawings`, `setTerminalStripDrawingStyle` |
| auto-numbering | `autoNums`, `addAutoNum`, `removeAutoNum`, `renameAutoNum`, `useConductorAutoNum`, `useElementAutoNum`, `numberElement`, `renumberElementAutoNum`, `freeElementNumbers`, `assignElementNumber`, `assignElementAutoNum` |
| the project database | `tables()`, `query`, `queryError`, `exportQuery` (read-only `SELECT`; see [the project database](project_database)) |
| plants and locations | `renamePlant`, `renameLocation` |
| checks, search | `checkContinuity`, `searchAndReplace` |
| undo | `undo`, `redo`, `canUndo`, `canRedo` |
| the window | `selectElement`, `deselectAll`, `selectedElements`, `zoomFit`, `zoomToContent`, `zoomReset`, `showMessage` |
| this installation | `houseStyle`, `setHouseStyle`, `log`, `apiSignatures` |

`tables` has two forms: with no argument it lists the database's tables and
views, with a sheet index the tables drawn on that sheet.

`saveFromDatabase(output)` writes `output` from the project database alone,
not from the drawing. It is a check more than a save: open the result and
compare it with the project to see whether the database holds the whole
project.

---

## Worked examples

### Export everything after a revision (the issue's original ask)

```js
// bump_and_export.js
qet.setTitleBlock("", ["revision=" + qet.projectTitle(), "date=today"]);
qet.save("");
qet.exportPdf(qet.filePath().replace(".qet", ".pdf"));
qet.exportBom(qet.filePath().replace(".qet", "_bom.csv"));
qet.log("Exported revision for " + qet.projectTitle());
```

```bash
qelectrotech --run bump_and_export.js panel.qet
```

### CI: fail the build if a project won't open or export

```bash
#!/bin/bash
set -e
for f in projects/*.qet; do
  qelectrotech --run ci_check.js "$f"
done
```

```js
// ci_check.js
if (qet.folioCount() === 0) {
  qet.log("ERROR: no folios in " + qet.filePath());
  throw new Error("empty project");
}
var ok = qet.exportPdf("/tmp/check.pdf");
if (!ok) throw new Error("PDF export failed");
```

A thrown error exits `1` and CI fails the step — no separate exit-code
plumbing needed.

### Place several elements from a list, then save

```js
var placements = [
  ["embed://…/relay.elmt",    100, 100],
  ["embed://…/contactor.elmt", 200, 100],
  ["embed://…/breaker.elmt",   300, 100],
];
for (var i = 0; i < placements.length; i++) {
  var p = placements[i];
  var uuid = qet.addElement(0, p[0], p[1], p[2]);
  if (!uuid) qet.log("failed to place: " + p[0]);
}
qet.save("");
```

---

## Errors and exit codes (headless)

| Situation | Exit code |
|---|---|
| Script ran to completion | `0` |
| Script threw an uncaught exception | `1` |
| Project failed to open | `1` |
| Missing `script.js` or `project.qet` argument | `2` |
| Script or project file not found | `2` |
| Scripting is off (no setting, no `QET_ENABLE_SCRIPTING=1`) | `3` |

An uncaught exception is reported as `Script error: <path>:<line>: <message>`
on stderr.

**A script is stopped after 30 seconds**, in the editor and headless alike,
so a loop that never ends cannot freeze the window or hang a CI job. It is
then reported like an uncaught exception. For a long job on a big project, set
`QET_SCRIPT_TIMEOUT_MS` (milliseconds) in the environment of the QElectroTech
that runs the script:

```bash
QET_ENABLE_SCRIPTING=1 QET_SCRIPT_TIMEOUT_MS=120000 qelectrotech --run tidy.js plant.qetz
```

A value that is not a whole number above 0 is ignored and the 30 seconds apply.

---

## Limitations, on purpose

Same three lines as the class-level scope in the source, kept here so a
change of mind shows up in one obvious place:

- **No arbitrary GUI actions.** See the "Navigate and message" section above
  for exactly why.
- **Export methods don't see unsaved edits** without an explicit `save()`
  first — see the callout above.
- **This is not a plugin system.** No script runs automatically, on open or
  otherwise; every run is explicit, either a `--run` invocation or a menu
  click. There is still no loadable-module directory and no way for a
  project file to carry or trigger a script — see
  **[Automating QElectroTech](api_reference)** for the file-format
  boundary this respects.

---

## See also

- **[CLI Reference](cli_reference)** — the export flags this feature wraps
- **[Automating QElectroTech](api_reference)** — the file-format and headless
  export ground this builds on
- **[MCP server](mcp_server)** — an AI assistant driving this engine through `qet_edit`/`qet_query`
- **[Script buttons](script_buttons)** — store a script and run it from a button
- **[Live mode](assistant_live_mode)** — an assistant running scripts in the open project
- **[Macro recorder](macro_recorder)** — record a task by hand for an assistant to script
- [PR #891](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/891) — implementation, with the exact tests run against it
- [Issue #162](https://github.com/qelectrotech/qelectrotech-source-mirror/issues/162) — the original request and design discussion

> Checked against build `5e424a6f0` on 2026-12-25 (upstream master; the fields of `qet.cableProperties()` only, read from source, `qetscriptapi.cpp`).
> Checked against build `7e82f9b88` on 2026-12-19 (`routeConductorsByUuid`: run headless with `--run` on a copy of `examples/industrial.qet`: three wires of one sheet routed (`"routed"`), a uuid listed twice and an unknown uuid (`""`, with the log line), an empty list (`"routed"`), thirteen wires (`"no-route"`, "a group is limited to 12 wires"); the orders tried, the ranking, the undo step name and the 4 px gap read from `qetscriptapi.cpp` and `conductorrouter.cpp`, not timed or tried on a tight layout by hand). Earlier: checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand with `--run`: `exportTerminalList`, `exportQuery` (a `SELECT`, an empty result, a `DELETE` refused with no file, a result past 100000 rows refused with no file), `conductorSegmentsByUuid`, `routeConductorByUuid`, `moveConductorSegmentByUuid`, and the three corner formats of `setConductorPathBetween` on `examples/industrial.qet`. The CSV bytes (byte-order mark, `;`, quoted fields) were read from `bomexport.cpp` and seen in the files.
> Checked against upstream master `98d04e2a9` (build-fast of `/home/user/qet-wiki-dec1`) on 2026-12-14. Run headless with `--run` on a copy of `examples/industrial.qet` with a 21-terminal strip in it: `setFolioProperty` / `folioProperty` with `date` (`today`, `20261214`, `now`, `null`, a bad value, one undo); `terminalStripLayoutProperties` and `setTerminalStripLayoutProperty`; `addTerminalStripDrawing` with a style, `terminalStripDrawings`, `setTerminalStripDrawingStyle` (also with an unknown style); `stripBridges` and `addStripPlanBridge` (two bridges at one terminal); `addCable` with a wire list, `cableProperties`, `setCableProperty`, `addCablePart` and `cableParts`. `tableQuery` and `setTableQuery` read from source, not run.
> Earlier: checked against build `7d5728e20` on 2026-12-05 (by hand: `mirrorElement`, `elementMirror`, `conductorPropertyByUuid`, `setConductorPropertyByUuid`, `setConductorPathBetween`, `exportCableList`, `saveFromDatabase` and `QET_SCRIPT_TIMEOUT_MS` run with `--run` on `examples/industrial.qet`; the terminal strip methods: read from source, not run). Earlier sections: checked against build `b49ce16c4` on 2026-11-27.

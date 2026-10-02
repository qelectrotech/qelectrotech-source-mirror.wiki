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

### Headless — `--run`

```bash
qelectrotech --run script.js project.qet
```

Opens the project, runs the script, exits. Exit codes match the rest of the
CLI: `0` success, `1` the script threw or the project failed to open, `2`
called wrongly (missing arguments, file not found).

```bash
#!/bin/bash
set -e
qelectrotech --run export_after_revision.js "$1"
```

### Interactive — "Run Script..."

**Projet → Exécuter un script...** opens a file picker (filtered to `*.js`)
and runs the chosen script against the *currently open* project. Useful for
one-off macros you don't want to wire into CI.

> **Status: pending.** [PR #1220](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1220)
> moves this entry to **Projet → Scripts → Exécuter un script...**, and adds
> stored scripts with their own button, icon and shortcut — see
> **[Script buttons](script_buttons)**.
> [PR #1219](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1219)
> makes a run from the editor **one undo step**, named *Script : &lt;name&gt;*,
> so one Ctrl+Z undoes the whole script; headless `--run` keeps one step per
> call. Neither is merged yet.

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
qet.exportBom(output)
qet.exportWiring(output)
qet.exportNets(output)
qet.exportLinks(output)
qet.exportInfo(output)                       // output may be "" for stdout
qet.setTitleBlock(output, ["revision=B", "date=today"])
qet.save(output)                             // output may be "" to save in place
```

All return `true`/`false`.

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

`deleteElement()` refuses to remove an element with a non-deletable terminal
(a linked master/slave, for instance) — same rule the Delete key follows.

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

> **Status: pending.** This section describes
> [PR #1214](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1214),
> not yet merged. Nothing here works until that lands.

```js
qet.setConductorDefault(folioIndex, property, value)   // -> false if refused
qet.conductorDefault(folioIndex, property)             // -> "" if unknown
```

The defaults in *Propriétés du folio* (*Sheet properties*): what wires drawn
later on the sheet start from, and the sheet-wide option
*activer l'option un texte par potentiel*, named `onetextperfolio`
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

> **Status: pending** — [PR #1219](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1219), not yet merged.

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

An uncaught exception is reported as `Script error: <path>:<line>: <message>`
on stderr.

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
- **[Script buttons](script_buttons)** — store a script and run it from a button _(pending, [PR #1220](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1220))_
- **[Live mode](assistant_live_mode)** — an assistant running scripts in the open project _(pending, [PR #1222](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1222))_
- **[Macro recorder](macro_recorder)** — record a task by hand for an assistant to script _(pending, [PR #1227](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1227))_
- [PR #891](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/891) — implementation, with the exact tests run against it
- [Issue #162](https://github.com/qelectrotech/qelectrotech-source-mirror/issues/162) — the original request and design discussion

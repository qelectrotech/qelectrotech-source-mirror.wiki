# DXF import and export

"DXF" in QET means two **unrelated** features that happen to share a file
format:

| | Direction | Where | How |
|---|---|---|---|
| **Export** | folio → `.dxf` | *File → Export*, alongside PDF/PNG/SVG | in-process, QET's own code |
| **Import** | `.dxf` → element geometry | the **element editor**'s *Import a DXF file* | shells out to a separate third-party program |

They don't round-trip each other and aren't part of the same code path. If
you're looking for "import a DXF drawing as a folio", that isn't what either
of these does — see §3.

Source: `sources/createdxf.{cpp,h}`, `sources/dxfpaintdevice.{cpp,h}`,
`sources/dxfexport.{cpp,h}` (with PR #1078),
`sources/dxf/dxftoelmt.{cpp,h}`.

---

## 1. Exporting a folio to DXF

*File → Export*, same dialog as PDF/PNG/SVG, one `.dxf` file per folio. The
border, title block and every diagram item on that folio are included.

In current builds DXF export is GUI-only: `--export-pdf`, `--export-png` and
`--export-svg` exist, but there is no DXF equivalent. The next section adds
one.

### From the command line: `--export-dxf`

> **Status: pending.** This section describes
> [PR #1078](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1078),
> not yet merged. Nothing here works until that lands — check the PR before
> trying any of this against your own build. This section will drop this
> notice once it does.

```bash
qelectrotech --export-dxf myproject.qet out/
qelectrotech --export-dxf myproject.qet out/ --show-terminals
```

- **One file per folio**, named like the PNG and SVG exports: the folio
  number on two digits, then its title — `01_General.dxf`,
  `02_Macro 3.dxf`. The output folder is created if it does not exist.
- **The same file the Export dialog writes**, with the dialog's default
  options, which come from the export settings in the preferences (border,
  title block and so on). Given the same settings, the two are
  byte-identical. The column numbers across the top border follow the
  preference that starts them at 0 or 1, so a machine with a different
  setting gives a different border.
- **`--show-terminals`** draws the terminals, as the dialog's option does.
- **Pictures** become outline boxes, as in the dialog (see below), and a
  note is printed saying so.
- **Scripts** run with `--run` get the same export as
  `qet.exportDxf(outDir, showTerminals)` — see
  **[JavaScript Scripting](scripting)**.

Exit codes are the same as the other exports: `0` success, `1` the export
failed (for example, the output folder cannot be written), `2` called wrongly.

**Two exports of the same folio give identical files**, so a DXF can be
compared with an earlier one to see what changed. That needs
[PR #1075](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1075),
which ships with this one: before it, every export wrote its entities in a
different order.

### Layers

> **Status: pending.** This section describes
> [PR #1079](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1079),
> not yet merged. Nothing here works until that lands — check the PR before
> trying any of this against your own build. This section will drop this
> notice once it does.

Until now everything in an exported DXF sat on **layer 0**, so a CAD program
could not tell the border from the wires. With this change each kind of
content goes on its own layer:

| Layer | What is on it |
|---|---|
| `QET_BORDER` | the folio frame, with its column and row headers |
| `QET_TITLEBLOCK` | the title block |
| `QET_SYMBOLS` | the drawing of each symbol |
| `QET_SYMBOL_TEXTS` | texts belonging to symbols: labels and the like |
| `QET_TERMINALS` | terminal markers, only when terminals are drawn (`--show-terminals` or the dialog option) |
| `QET_WIRES` | the wires |
| `QET_WIRE_NUMBERS` | the texts on wires |
| `QET_JUNCTIONS` | junction dots |
| `QET_TEXTS` | free texts |
| `QET_XREFS` | cross-references: contact tables beside a master, labels beside a slave |
| `QET_SHAPES` | lines, rectangles, ellipses and polygons drawn on the folio |
| `QET_TABLES` | tables such as the parts list |
| `QET_IMAGES` | the outline boxes that stand in for pictures |

The names are fixed and English, whatever language QElectroTech runs in, so
a CAD user's layer filters and scripts keep working. The `QET_` prefix keeps
them together in the layer list and apart from the receiving drawing's own
layers.

![Left: a folio as exported. Middle: the same file with the border, title block and tables layers switched off. Right: the wires layer recoloured red and the symbols layer blue](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/dxf-layers.png)

*`2612_ats_singlephase.qet`, folio 1, exported with this change and rendered
with ezdxf. Only layer settings in the viewer differ between the three.*

**Colours.** Where QElectroTech sets no colour of its own, entities take
their layer's colour (*BYLAYER*), so recolouring a layer in the CAD program
recolours everything on it. The file still looks the same when opened, since
every layer starts white on black, black on white. Wires keep the colour they
have on the folio: until this change every wire was exported in the default
colour, and 723 of the 3,190 wires in the example projects lost theirs. A
two-colour wire gets its main colour.

**What does not change:** the lines themselves, their positions and the DXF
version. Only the layer each entity is on and its colour code differ from an
older export.

Not included yet: an option to put everything back on layer 0, symbols as
DXF blocks, and dashed wires (they come out continuous).

### How it's rendered

Rather than a separate DXF-specific drawing pass, QET reuses the exact same
`paint()` code every element and shape already has for screen/PDF/PNG
rendering. A custom `QPaintEngine` (`DxfPaintEngine`) sits behind a
`QPainter`, intercepts the small set of drawing calls those `paint()`
methods actually make, and translates each into a DXF entity instead of
pixels. That's a deliberate design choice: an item's rendering code is
"already correct" for every other export, so DXF export can't drift out of
sync with what you see on screen — it draws the same calls, just recorded
differently.

### What that costs — real fidelity limits

The DXF dialect targeted (AC1006) and the deliberately narrow set of
translated calls mean some things don't come across:

| QET drawing call | DXF result |
|---|---|
| Lines | `LINE` |
| Rectangles | `LWPOLYLINE` outline — **no fill**, even if the rectangle is filled on screen (this DXF dialect has no filled-rectangle primitive) |
| Ellipses/circles | `CIRCLE` or a full-sweep arc |
| Arcs | a sequence of straight `LINE` chords, not a true DXF arc entity |
| Polygons | `LWPOLYLINE` |
| Text | `TEXT` |
| Filled paths | outline only, same as rectangles — no `HATCH` |
| **Images / pixmaps** | **not exported.** DXF has no raster-image entity in this dialect; a placeholder rectangle is drawn in the image's position, size and rotation instead, so layout is preserved but the picture itself is not |

Anything outside this list (gradients and similar) is **not silently
dropped** — it logs a warning, on the principle that a caller should find out
immediately that something wasn't exportable rather than get a DXF file
quietly missing content.

If your drawing relies on filled shapes, hatching, or embedded images
surviving into DXF, they won't — plan around outlines and text.

---

## 2. Importing a DXF into an element

This is a **symbol-authoring** tool, found in the **element editor**
(*File → Import a DXF file*), not the diagram/folio editor. It reads
geometry out of a `.dxf` and adds it as drawing primitives to the element you
currently have open — a way to trace or reuse CAD line art when drawing a new
symbol, not a way to bring a DXF schematic into a project.

### It needs a separate program

Unlike export, import is **not built into QET**. It shells out to
**`dxf2elmt`**, a third-party console tool
([Vadoola/dxf2elmt](https://github.com/Vadoola/dxf2elmt/releases)) that QET
looks for next to itself (`<data dir>/binary/dxf2elmt`, or `.exe` on Windows).
If it isn't found, QET shows a dialog with the download link and the folder
to unzip it into, rather than failing silently — the same pattern as
`qet_tb_generator` for terminal block generation (see
**[Automating QElectroTech](api_reference)**).

QET runs it as `dxf2elmt <file> -v`, reads its stdout as the resulting
`.elmt` XML, and pushes it onto the element editor's undo stack as one
operation. On a large DXF, a warning dialog tells you the import may take a
while before it starts.

Since `dxf2elmt` is a separate project, its own interpretation of DXF
entities — what maps to what, and its own limitations — lives with that
project, not with QET.

---

## 3. What neither of these is

- **Not a way to place a DXF drawing on a folio as-is.** Import only feeds
  the element editor.
- **Not round-trip safe.** Export's outline-only, no-image limitations (§1)
  mean a `.dxf` written by QET is not a faithful source to import back,
  even setting aside that import and export use entirely different code.
- **Not a general CAD interchange path**, in the sense of preserving blocks
  or DXF metadata beyond raw geometry — both directions work at the level of
  individual drawing primitives. Export puts content on named layers once
  [PR #1079](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1079)
  lands (§1, *Layers*).

---

See also: **[Automating QElectroTech](api_reference)** ·
**[CLI Reference](cli_reference)** ·
**[Linking elements](element_linking)**

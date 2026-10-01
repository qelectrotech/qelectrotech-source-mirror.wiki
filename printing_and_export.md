# Printing and exporting

Getting a drawing out of QElectroTech goes down one of three paths, and they
are not the same code with different buttons — they have different options and
different defaults.

| You want | Use | What it is |
|---|---|---|
| Paper, or a PDF | **File → Print**, or **File → Export to PDF** | the same window, with the output format switched |
| PNG, JPEG, BMP, SVG or DXF | **File → Export to images** | a per-sheet dialog with its own size controls |
| The same thing from a script | `qelectrotech --export-pdf` / `--export-png` / `--export-svg` | see **[CLI reference](cli_reference)** |

---

## 1. Print and PDF are one window

**File → Export to PDF** opens the print window with the output format set to
PDF. Everything below applies to both.

You get a sheet list with **check all** / **uncheck all**, a live preview, and
these options:

| Option | Default | Effect |
|---|---|---|
| **Fit in page** | on | scale each sheet to the paper. Turn it off to print at true size, which may span several sheets |
| **Use full page** | off | ignore the printer's unprintable margin and use the whole sheet. Only do this if the printer really can |
| **Draw border** | on | the frame with row and column headers |
| **Draw title block** | on | the title block |
| **Keep conductor colours** | on | print wires in their colours rather than black |
| **Draw terminals** | off | the small terminal marks on elements |
| **Draw terminal names** | off | their labels |
| **Component information** | off | **PDF only** — see below |

There is deliberately **no grid option here**: the editor grid is never printed.

### Picking sheets by date

Above the sheet list is a date filter — **Toutes les dates**, **À partir de la
date du**, **À la date du**. It does not filter the printout; it **ticks and
unticks the sheet list for you**, using each sheet's title-block date:

| Choice | Ticks |
|---|---|
| All dates | every sheet |
| From the date | sheets dated on or after the date you pick |
| On the date | sheets dated exactly that date |

That makes "print everything revised since the 3rd" one click rather than
forty. You can still tick and untick by hand afterwards.

Settings are remembered under `print/default/…`, separately from the image
export's — changing one does not change the other.

### Two things a QElectroTech PDF does that people do not expect

- **Cross-references become clickable.** Cross-references and sheet reports are
  turned into internal hyperlinks, so clicking a reference in the PDF jumps to
  the sheet it points at. This happens automatically, on both the GUI and the
  command-line path — nothing to switch on.
- **Component information can be attached as pop-up annotations.** Tick
  **Component information** (only shown when the output is a PDF) and each
  element's information fields are attached to it as a PDF annotation a reader
  can open. Sheet reports and slave elements are skipped.

---

## 2. Exporting images

**File → Export to images** is a different dialog: one row per sheet, each with
its own file name, **width × height**, a **keep ratio** toggle, a **reset
size** button, a **preview**, and a **copy to clipboard** button. Plus select
all / deselect all.

Formats:

| Format | Notes |
|---|---|
| **PNG** | lossless raster, the usual choice |
| **JPEG** | lossy; poor for line drawings |
| **Bitmap** | uncompressed raster |
| **SVG** | vector — scales without loss, and can have a transparent background |
| **DXF** | vector for CAD exchange — see **[DXF import & export](dxf)** |

### The shared rendering options

These apply to image export, and their out-of-the-box values are:

| Option | Default | Notes |
|---|---|---|
| **Exported area** | border | the sheet **with** its border and title block. The alternative is elements only — the drawing cropped to its content |
| **Draw grid** | off | |
| **Draw border** | on | |
| **Draw title block** | on | |
| **Draw terminals** | off | |
| **Draw terminal names** | off | |
| **Transparent background** | off | SVG only |
| **Coloured conductors** | on | off renders wires in black |

Remembered under `export/default/…`. The destination folder defaults to your
documents folder, and falls back to it if the saved folder no longer exists.

> **Guides are not an option.** `draw_guides` exists as a stored property and
> is written to your settings, but no dialog offers it and the print path forces
> it off. Guides never reach an export.

---

## 3. Which path to use

| Situation | Path |
|---|---|
| Sending a schematic to someone | PDF — it keeps the clickable cross-references |
| Putting a sheet in a document or an email | PNG at a chosen size |
| Handing a drawing to another CAD tool | SVG or DXF |
| A sheet for the web, over a coloured background | SVG with a transparent background |
| The same export every week | the command line — see **[CLI reference](cli_reference)** |

---

## 4. Things worth knowing

- **The editor grid is never in the output.** Grid and guides are off by
  default for image export and are not offered at all when printing.
- **"Fit in page" is on by default**, so a printed sheet is scaled to the
  paper. If you need true scale, turn it off and expect more sheets.
- **Elements-only area crops to the drawing**, which is usually what you want
  for a figure in a document and never what you want for a drawing someone has
  to read on its own.
- **Print settings and image-export settings are separate.** Setting up one
  does not set up the other.
- **SVG transparency only applies to SVG.** Ticking it for a PNG does nothing.
- **The sheet background colour is screen-only for printing.** The background
  chosen with the *Couleur de fond du folio* button on the *Affichage* toolbar
  is used by **File → Export to images**, which exports what you see, but
  printing and PDF always use white, and so do command-line exports.

---

## See also

- **[CLI reference](cli_reference)** — the same exports from a script, plus the
  CSV ones (parts list, wiring list, nets)
- **[DXF import & export](dxf)** — two unrelated features sharing a format
- **[Building a nomenclature query](nomenclature_query)** — parts lists and
  summaries, which are built as tables rather than exported as pictures
- **[Conductors](conductors)** — the colour options the exports honour
- **[User manual](user_manual)** — the walkthrough

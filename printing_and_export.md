# Printing and exporting

Getting a drawing out of QElectroTech goes down one of three paths, and they
are not the same code with different buttons — they have different options and
different defaults.

| You want | Use | What it is |
|---|---|---|
| Paper, or a PDF | **File → Print**, or **File → Export in pdf** | the same window, with the output format switched |
| PNG, JPEG, BMP, SVG or DXF | **File → Export** | a per-sheet dialog with its own size controls |
| The same thing from a script | `qelectrotech --export-pdf` / `--export-png` / `--export-svg` / `--export-dxf` | see **[CLI reference](cli_reference)** |

---

## 1. Print and PDF are one window

**File → Export in pdf** opens the print window
with the output format set to PDF. Everything below applies to both.

You get a sheet list (**Sheets to print**) with **Check all** / **Uncheck all**, a live preview, and
these options. When the project has [folio groups](folio_groups), a list **Check one group...** under **Uncheck all** ticks the sheets of one group or sub-group and unticks the rest: see *Printing one folio group* below.

| Option | Default | Effect |
|---|---|---|
| **Fit sheet to page** | on | scale each sheet to the paper. Turn it off to print at true size, which may span several sheets |
| **Use the whole page** | off | ignore the printer's unprintable margin and use the whole sheet. Only do this if the printer really can |
| **Draw the border** | on | the frame with row and column headers |
| **Draw the title block** | on | the title block |
| **Keep conductors colors** | on | print wires in their colours rather than black |
| **Draw terminals** | off | the small terminal marks on elements |
| **Draw the names of the terminals** | off | their labels |
| **Enter the component details** | off | **PDF only** — see below |
| **Include the project file** | off at every export | **PDF only** — attaches the project to the PDF, see *The project file inside the PDF* |
| **Mark the target of a jump** | off, remembered | **PDF only** — a red frame around the target of a cross-reference jump, see *Marking the target of a jump* |
| **Add a bookmark for each folio** | off, remembered | **PDF only** — one bookmark per folio, see *Bookmarks* |
| **Make the folio report arrows links** | off, remembered | **PDF only** — the arrow of a linked folio report leads to the other end, see *Marking the target of a jump* |

A project drawn in millimetres also gets **To scale** and **Centre on the sheet**, which print at real size and never shrink a sheet: see **[Drawing to scale](drawing_to_scale)**.

There is deliberately **no grid option here**: the editor grid is never printed.

### The preview toolbar

**File → Print** first shows the system's print dialog (*Print options*) to
choose the printer; its **Print** button opens this window, it does not print
yet. **File → Export in pdf** opens the window directly, titled *Export to
PDF*. The toolbar along the top, icons only:

| Button | What it does |
|---|---|
| **Fit to width**, **Fit to page** | zoom the preview to the width of a page, or to a whole page |
| **Zoom Out**, **Zoom In** | |
| **Landscape**, **Portrait** | the paper's orientation |
| **First page**, **Previous page**, **Next page**, **Last page** | move through the preview |
| **Show single page**, **Display facing pages**, **Display all pages** | one page at a time, two side by side, or every page |
| **Page layout** | paper size, orientation and margins. On Windows and macOS, when the output is a PDF, QElectroTech shows its own **PDF page layout** dialog (**Paper**, **Orientation**, **Margins**), because the system's one only works with a printer |

Beside **Sheets to print** a **Layers** tab chooses which layers are printed —
see [Layers](layers) §9. The button at the bottom right, **Print** or **Export
in pdf**, does the work.

### Picking sheets by date

Above the sheet list is a date filter. It does not filter the printout; it **ticks and
unticks the sheet list for you**, using each sheet's title-block date:

| Choice | Ticks |
|---|---|
| **All dates** | every sheet |
| **From the date of** | sheets dated on or after the date you pick |
| **In date of** | sheets dated exactly that date |

That makes "print everything revised since the 3rd" one click rather than
forty. You can still tick and untick by hand afterwards.

Settings are remembered under `print/default/…`, separately from the image
export's — changing one does not change the other.

### Two things a QElectroTech PDF does that people do not expect

- **Cross-references become clickable.** Cross-references and the labels of
  sheet reports are turned into internal hyperlinks, so clicking a reference in
  the PDF jumps to the sheet it points at. (The arrow of a sheet report is a
  link only if you tick **Make the folio report arrows links**, below.) This happens automatically, on both the GUI and the
  command-line path — nothing to switch on.
- **Component information can be attached as pop-up annotations.** Tick
  **Enter the component details** (only shown when the output is a PDF) and each
  element's information fields are attached to it as a PDF annotation a reader
  can open. Sheet reports and slave elements are skipped.

### The project file inside the PDF

Tick **Include the project file** (only shown when the output is a PDF) and the
PDF carries the project as an attachment named `<project>.qet`, the same file
**File → Save a copy for an older QElectroTech** writes. A PDF viewer lists it
among the attachments. The
**[PDF import](pdf_import)** reads such a PDF by simply writing the attached
project back, byte for byte, instead of recognising symbols.

- **Whoever gets the PDF gets the whole project**, all folios. The box's tooltip
  says so, and the box starts **unticked at every export**: it is the one PDF
  option that is not remembered.
- Qt writes the PDF first; the attachment is added afterwards as an incremental
  update, so what Qt wrote is left as it was. If the attachment cannot be written,
  the PDF stays as Qt wrote it and the window says *The PDF was written, but the
  project file could not be put into it.* On the command line the message is
  `Could not put the project into <file>.` and the exit code is 1.
- The file grows by the size of the project.
- From a script: `qelectrotech --export-pdf --embed-project project.qet out.pdf`.
  With `SOURCE_DATE_EPOCH` set the PDF is still the same, byte for byte, every
  time.

### Bookmarks

**Add a bookmark for each folio** gives the PDF one bookmark per folio, in
folio order, and the PDF opens with the bookmarks pane shown. A bookmark reads
**folio number + title**: the folio number the title block shows, or the
folio's position in the project when that is empty, then a space and the
folio's title. A folio without a title gets the number alone. In the window the
bookmarks are those of the sheets ticked in **Sheets to print**; on the command
line, `--bookmarks`, one for every folio. The box is remembered.

### Marking the target of a jump

Cross-references in a PDF jump to the page and place of their target. With
**Mark the target of a jump** ticked, a **red frame blinks around the target**
(every 500 ms, for 5 seconds) after the jump, so you see which contact on the
page was meant. From a script: `--mark-jump-targets`. The box is remembered.

- It works in Acrobat, Chrome and Edge. The PDF then holds form fields and
  JavaScript, which is what draws the frame; a viewer without JavaScript still
  jumps, without the frame.
- A **PDF/A** file never gets the frames (PDF/A allows no JavaScript).

### Making the folio report arrows links

In a PDF, the **label** next to a linked folio report is always a link to its
other end. With **Make the folio report arrows links** ticked (tip: *The arrow
of a linked folio report leads to the report at the other end too, not only its
label.*), the **arrow itself** is a link as well, as a double click on it is in
the editor. The box is off by default, so a PDF has the links it always had
unless you ask. It is remembered, and only shown when the output is a PDF.
From a script: `--link-report-arrows`. It is independent of **Mark the target
of a jump** and works without it.

![Export to PDF: the PDF-only boxes ticked](images/pdf-export-options.png)

The four switches go together:

```bash
qelectrotech --export-pdf project.qet out.pdf --embed-project --bookmarks --mark-jump-targets --link-report-arrows
```

On any export other than `--export-pdf` each of them is reported on stderr
(`--embed-project applies to --export-pdf only; ignored.`) and has no effect.

### Printing one folio group

When the project has [folio groups](folio_groups) (a group typed in the
folio properties, or just a plant), a list sits under **Uncheck all**. Its
first line is **Check one group...**; the others are the groups, each followed
by its sub-groups, with the number of folios each picks. Choosing a line
**ticks the sheets of that group and unticks all the others**; the list goes
back to *Check one group...* and you can still tick single sheets. Choosing a
group picks the sheets of its levels below it too (*Packing line* picks
*Packing line / Cabinet CP1*). Sheets with no group are picked by **Check
all** only. There is no list when the project has no groups and no plants.

![The print window with the list Check one group... opened under Uncheck all](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/folio-groups-print-list.png)

From a script, `--folio-group "Packing line / Cabinet CP1"` (and
`--folio-subgroup`) does the same for `--export-pdf`, `--export-png`,
`--export-svg` and `--export-dxf`: see [Folio groups](folio_groups#5-printing-or-exporting-one-group)
and [CLI reference](cli_reference). The image dialog **File → Export** has
no group list yet.

### Portrait and landscape sheets in one PDF

When a project mixes portrait and landscape sheets, **File → Export in pdf**
gives each sheet a page turned its own way: a portrait sheet gets a portrait
page instead of being shrunk onto a landscape one. The paper size chosen in the
window (A4, A3, ...) is kept for every page; only the orientation changes.
Clickable cross-references land in the right place on a turned page.

| Applies | Does not apply |
|---|---|
| the PDF written by **File → Export in pdf**, with **Fit sheet to page** ticked (the default) | the preview in the window, which shows every page in one orientation (a limit of Qt's preview) |
| | printing to a printer, which keeps one orientation for the whole document (only Qt's PDF output can change it between pages) |
| | **Fit sheet to page** unticked: a sheet split over several pages keeps the orientation chosen in the window |

A project whose sheets all share one orientation exports as before. Until
[PR #1481](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1481)
(merged 14 October 2026, issue
[#1480](https://github.com/qelectrotech/qelectrotech-source-mirror/issues/1480)),
every page used the orientation picked in the window, landscape unless changed.
The command line already did this: see *Page size of a command-line PDF* below.

### The same PDF every time (command line)

Exporting the same project twice used to give two PDFs that differed, even
though every page looked the same: the files carried the time of the export and
a random document id, and the clickable cross-reference links were written in a
different order each run. That gets in the way when PDFs are kept under version
control, compared to find out what changed, or built automatically.

- **Link order is now fixed**, in the print window's PDF and in
  `--export-pdf` alike: the links are the same as before, written in a fixed
  order ([PR #1255](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1255)).
- **With the `SOURCE_DATE_EPOCH` environment variable set**, `--export-pdf`
  writes the same file, byte for byte, for the same project. The variable is
  the standard one from [reproducible-builds.org](https://reproducible-builds.org/docs/source-date-epoch/):
  a number of seconds since 1 January 1970, UTC. The PDF's creation and
  modification dates become that time, and its document id is worked out from
  the pages themselves, so the same pages give the same id even when the
  project was generated again from the same data, and wherever the file is
  written.

  ```bash
  SOURCE_DATE_EPOCH=$(git log -1 --format=%ct) \
      qelectrotech --export-pdf project.qet project.pdf
  ```

  A value that is not a whole number of seconds is reported and ignored.
  Without the variable nothing changes: the PDF carries the time of the export.

  Only the command line reads it. A PDF made by hand from the print window
  always carries the real date, which is what a person exporting by hand wants.

This came in over three changes in early October 2026
([#1257](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1257),
[#1286](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1286),
[#1317](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1317)).
With a build older than the last of them, two exports can still differ.

### Page size of a command-line PDF

`--export-pdf` sizes each page of the PDF to its sheet, so a project mixing A4
and A3 sheets gives a PDF with A4 and A3 pages. A sheet within 3 points of a
standard paper size gets exactly that paper size, in either orientation: an A3
landscape sheet is an A3 landscape page. (Until
[PR #1249](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1249),
merged 2 October 2026, only upright sheets were matched, and a landscape A3
sheet came out as a page slightly off A3: 1190 × 841 points instead of
1191 × 842.)

### Making a sheet an A4, A3, ... page

A sheet's size is set by its columns and rows, in the **Sheet size** box of
**Edit → Sheet properties** (Ctrl+L). The same box has a **Format** choice
that sets them for a paper size in one click:

![The Sheet size box of the Sheet properties dialog after picking A3 Landscape under Format: 27 columns of 58 px and 14 rows of 75 px](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/sheet-paper-format.png)

| Choice | Does |
|---|---|
| **Custom** | nothing: the columns and rows are yours. The orientation choice is greyed out |
| **A0** to **A5**, with **Landscape** or **Portrait** | sets the number of columns and rows, and their width and height, so that the whole sheet, **title block included**, is that paper size |

- **The cells stay close to the size they had.** With the default 60 × 80 px
  cells, A4 landscape gives 19 columns of 58 px and 9 rows of 80 px.
- **Sizes are measured at 96 dots per inch**, the scale the PDF export uses, so
  a sheet set to A3 landscape exports as an A3 landscape PDF page. With
  unusual cell sizes a sheet can come out a few millimetres short, because
  cell sizes are whole pixels.
- **The choice shows what the sheet already is.** A sheet whose size matches a
  paper format shows that format when the dialog opens; any other shows
  **Custom**. Changing a column or row by hand switches it back to **Custom**
  unless the result still matches.
- **Changing the title block template afterwards, in the same dialog, fits the
  sheet again.** A template too tall for the paper leaves it at **Custom**.
- **Nothing new is saved.** The project stores the columns and rows as it
  always has; older versions open the sheet at the same size.
- **Keep the number of columns and rows** (the tick box under the paper size and orientation, off by default, remembered) changes what picking a paper does. By default the cells keep their size and their number changes. Ticked, the number of columns and rows stays as it is and each cell grows or shrinks to fill the paper, in whole pixels (the sheet can end up to a pixel per cell short of the paper). The drawing on the sheet keeps its size and place. Tip: *When a paper format is chosen, keep the number of columns and rows and make them wider or narrower to fill the paper, instead of keeping their size and changing their number.* Ticking or unticking it after a paper was picked fits the sheet again; it is on the new-sheet defaults too.

The same box is on the defaults for new sheets: **Project → Project
properties**, page **New sheet**, for the current project, and **Settings →
Configure QElectroTech**, page **New project**, for new projects.

There is no Letter or Legal, no size typed in millimetres, and no printing to
true scale. Added by
[PR #1362](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1362),
merged 7 October 2026.

---

## 2. Exporting images

**File → Export** is a different dialog: one row per sheet, each with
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

These are in the dialog's **Rendering options** box, and
their out-of-the-box values are:

| Option | Default | Notes |
|---|---|---|
| **Export the whole sheet** / **Export elements only** | whole sheet | the sheet **with** its border and title block, or only the drawing, cropped to its content |
| **Draw the grid** | off | |
| **Draw the border** | on | |
| **Draw the title block** | on | |
| **Draw terminals** | off | |
| **Draw the names of the terminals** | off | |
| **SVG-background transparent** | off | SVG only |
| **Keep conductors colors** | on | off renders wires in black |
| **DXF: symbols as blocks** | off | DXF only — see **[DXF](dxf)** |
| **DXF: symbol texts as attributes** | off | DXF only, needs the option above — see **[DXF](dxf)** |
| **SVG: smaller pictures** | off | SVG only — see below |

### SVG: smaller pictures

An SVG stores every picture at its full resolution, however small it is shown
on the sheet. A sheet with a few phone photos shown at a tenth of their size
makes an SVG of hundreds of megabytes that takes minutes to write.

Tick **SVG: smaller pictures** and each picture is stored at **four times the
size it is shown on the sheet** (about 375 dpi on paper) instead. A picture
that is already smaller than that is stored whole. The file is much smaller and
still sharp when printed; the difference only shows when zooming far into
photo detail.

Measured on a 263 MB project with 22 photos, one SVG export:

| | default | **SVG: smaller pictures** |
|---|---|---|
| file | 270 MB | 57 MB |
| time (20 s of it opening the project) | 84.9 s | 34.5 s |

The factor of four is fixed. The option changes nothing but the SVG export: the
screen, printing, PDF and PNG keep the full pictures, and so does the project
file. Like the other rendering options it is remembered, and the *Export*
page of **Settings → Configure QElectroTech** sets its default. From the
command line it is `--svg-small-pictures` — see
**[CLI reference](cli_reference)**. Added by
[PR #1478](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1478),
merged 14 October 2026.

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
| A PDF kept in version control, or compared with last week's | `--export-pdf` with `SOURCE_DATE_EPOCH` set — see *The same PDF every time* |

---

## 4. Things worth knowing

- **The editor grid is never in the output.** Grid and guides are off by
  default for image export and are not offered at all when printing.
- **"Fit sheet to page" is on by default**, so a printed sheet is scaled to the
  paper. If you need true scale, turn it off and expect more sheets.
- **Elements-only area crops to the drawing**, which is usually what you want
  for a figure in a document and never what you want for a drawing someone has
  to read on its own.
- **Cross-references at the bottom of a sheet no longer print over each
  other.** When cross-references are placed at the bottom of the sheet
  (**Positioning:** **Footer**, in the project's cross-reference
  properties), two coils in one column used to draw their references on the
  same spot, which then printed as an unreadable overlap. Where the texts would
  overlap, the higher element's reference now goes above the other; the
  checkbox **Stack references whose texts overlap** (on by default) turns that off. See
  **[Linking elements](element_linking)**.
- **Drawing aids are never printed or exported.** A symbol whose definition sets
  the kind information `drawing_aid="true"` only steers the drawing (an
  interruption point that stops the automatic connections is one). It is left
  out of printing, PDF, images, SVG and DXF. See
  **[Drawing aids](drawing_aids)** §11. Added in #1866.
- **Print and SVG export on macOS and on odd screen resolutions.** Print preview,
  the printout and an SVG export from *File → Export* showed only part of the
  sheet on macOS: the right-hand columns, the bottom row and the title block were
  cut off, whatever *Fit sheet to page* was set to. Both draw the sheet as a
  recorded picture and play it back, and Qt scales that playback by the screen's
  resolution, which is 96 dpi on most screens but 72 on macOS; the code assumed
  96. The printout was 1.33 times too big, and the SVG kept only 75 % of the sheet.
  Linux setups with another screen resolution (`Xft.dpi`, `QT_FONT_DPI`) printed
  at the wrong size too. Nothing changes where the screen is 96 dpi. Fixed in
  #1987 (issue #1977).
- **Print settings and image-export settings are separate.** Setting up one
  does not set up the other.
- **SVG transparency only applies to SVG.** Ticking it for a PNG does nothing.
- **The sheet background colour is screen-only for printing.** The background
  chosen with the *Sheet background color* button on the *Display* toolbar
  is used by **File → Export**, which exports what you see, but
  printing and PDF always use white, and so do command-line exports.

---

## See also

- **[PDF import](pdf_import)** — turning a PDF made here back into a project
- **[CLI reference](cli_reference)** — the same exports from a script, plus the
  CSV ones (parts list, wiring list, nets)
- **[DXF import & export](dxf)** — two unrelated features sharing a format
- **[Building a nomenclature query](nomenclature_query)** — parts lists and
  summaries, which are built as tables rather than exported as pictures
- **[Conductors](conductors)** — the colour options the exports honour
- **[User manual](user_manual)** — the walkthrough

> Checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand: *Export in pdf* opened on a project with groups, **Check one group...** list opened and a group chosen, the four PDF-only boxes ticked (the new **Make the folio report arrows links** is last); `--folio-group` on the command line. Read from source only: the effect of **Make the folio report arrows links** in the PDF (`pdf_links.cpp`) and of **Keep the number of columns and rows** (`borderpropertieswidget.cpp`, the box was not clicked). Not run: a printed or saved PDF.
> Earlier: checked against upstream master `98d04e2a9` on 2026-12-14 (build-fast of that tree: *Export to PDF* opened on `examples/industrial.qet` and the three new boxes ticked; the command-line PDFs of `examples/schema_indus.qet` made with `--embed-project --bookmarks --mark-jump-targets` and the attachment read back by the PDF import; the labels, defaults, bookmark text, 500 ms / 5 s timing and the PDF/A rule read from `projectprintwindow.cpp`, `cli_export.cpp`, `pdf_links.cpp`).
> Earlier: checked against build `7d5728e20` on 2026-12-05 (by hand: the preview toolbar, *Print options* and *Export to PDF* opened on `examples/industrial.qet`, nothing printed; what each button does read from source, `projectprintwindow.cpp`).
> Earlier: checked against build `3a06a1c6d` on 2026-12-01 (the sentence on printing to scale; the rest of the page as checked before).
> Earlier: checked against build `b49ce16c4` on 2026-11-27 (read from source: the labels, menus and defaults in the sections added on 2026-11-27, checked against that build's source; not run).

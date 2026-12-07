# Drawing to scale (millimetres and the module M)

By default a QElectroTech folio is drawn in screen pixels, and nothing says how long a pixel is on paper. A printed folio comes out smaller or larger depending on the paper and on whether **Fit sheet to page** is ticked. That is fine for a picture, but not for a drawing that has to follow IEC 61082-1, which gives the grid, line widths, text heights and wire spacing in millimetres, as multiples of a **module M**.

A project can now be **drawn to scale**. One 10 px grid step is then exactly M millimetres on paper, the symbol library already sits on that grid, and printing, PDF, DXF, paper sizes, wire widths, text heights, dimensions and two new checks all use that one scale.

**Nothing changes for an existing project.** The setting is off unless you choose it, and a project that does not use it saves nothing extra.

| Want to... | Section |
|---|---|
| Switch a project to millimetres and pick M | [1](#1-switch-it-on) |
| Know what a grid step is on paper | [2](#2-what-one-grid-step-means) |
| Print or export a PDF at real size | [3](#3-printing-to-scale) |
| Export a PDF from the command line | [4](#4-pdf-from-the-command-line) |
| Export a DXF in millimetres | [5](#5-dxf-in-millimetres) |
| Pick A3, A4... for a folio | [6](#6-paper-sizes-and-the-10-mm-margin) |
| Set wire widths, text heights and dimensions in mm | [7](#7-widths-text-heights-and-dimensions-in-mm) |
| Find wires too close together or text over a wire | [8](#8-the-two-new-checks) |
| See what old projects do | [9](#9-existing-projects) |
| Know the limits | [10](#10-limits) |

---

## 1. Switch it on

Open the project's properties (**Project → Project properties**) and stay on the **General** page. Two lists are next to each other:

![The General page of Project properties with Drawing scale set to Millimetres (10 px grid = M) and Module M set to 2.5 mm (recommended)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/drawing-to-scale-properties.png)

| Setting | Choices |
|---|---|
| **Drawing scale:** | **As before (pixels)** (the default) or **Millimetres (10 px grid = M)** |
| **Module M:** | **1.8 mm**, **2.0 mm**, **2.5 mm (recommended)**, **3.5 mm**, **5.0 mm**. Enabled only when the scale is Millimetres. |

The five modules are the ones IEC 61082-1 (clause 5.7.3.2) allows. **2.5 mm is the recommended one**, and it is what you get if you do not choose. The scale is its own setting, not tied to the **Drawing standard** list above it, so NFPA projects can use it too.

Changing the scale or M redraws what depends on it (the thin pen of symbols, the text of dimensions), and the print window reads it when it opens. **The drawing is not resized.** A folio, a wire width in pixels and a text size in points keep their stored values, so nothing moves on the sheet. Only what they measure on paper changes.

---

## 2. What one grid step means

In a millimetre project one 10 px grid step is M. Everything else follows from that:

| Module M | One grid step | Pixels per mm |
|---|---|---|
| 1.8 mm | 1.8 mm | 5.56 |
| 2.0 mm | 2.0 mm | 5 |
| **2.5 mm (recommended)** | 2.5 mm | 4 |
| 3.5 mm | 3.5 mm | 2.86 |
| 5.0 mm | 5.0 mm | 2 |

Pixels per mm is `10 / M`. At the recommended 2.5 mm, 1 px is 0.25 mm and 2 px is 0.5 mm, which already match the ISO line series.

Without the setting, a grid step is not a fixed length: with **Fit sheet to page** it is about 2.9 mm for the default folio on A4 landscape, and about 4 mm on A3. The symbol library and every coordinate stay as they were; only the meaning on paper is now fixed.

---

## 3. Printing to scale

**File → Print** (or **File → Export in pdf**) opens the print window described in [Printing and export](printing_and_export). In a millimetre project it has two extra options, both **ticked by default**. They are not shown in a project drawn in pixels.

![The print window of a millimetre project with To scale (M = 2.5 mm) and Centre on the sheet both ticked, and Fit sheet to page greyed out](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/drawing-to-scale-print.png)

| Option | Does |
|---|---|
| **To scale (M = 2.5 mm)** | Prints each sheet at its real size: 10 px of the drawing are M mm on paper. The number in the label is the project's M. While it is ticked, **Fit sheet to page** is greyed out and does not apply. |
| **Centre on the sheet** | Centres a sheet that fits on one page, moved in only as far as the printer's margins need. Available only while **To scale** is ticked. Unticked, the sheet starts at the top left. |

What you get:

- **Sheet fits the page.** It prints at 1:1, centred on the paper.
- **Sheet larger than the paper.** It is **split over several pages at scale. It is never shrunk**, because a shrunk print is not to scale.
- **PDF.** Each sheet gets one page at 1:1 with its cross-reference links. With **Centre on the sheet**, the page is the smallest A size (A5 to A0) that holds the sheet, with the sheet centred on it. Without it, the page is the sheet's own size; a sheet within 3 points of a standard size, and not larger, gets that standard page.
- **Print preview** shows the paper pages.

Untick **To scale** to fall back to the usual **Fit sheet to page** behaviour for that print.

---

## 4. PDF from the command line

`qelectrotech --export-pdf` does by default what the print window does with both options ticked: one page per sheet, at 1:1, centred on the smallest A sheet that holds it. See [CLI reference](cli_reference) and [Page size of a command-line PDF](printing_and_export#page-size-of-a-command-line-pdf).

---

## 5. DXF in millimetres

A DXF exported from a millimetre project is **1:1 in millimetres**: 1 px is written as `1 / (pixels per mm)` mm, and the file declares its unit as millimetres (`$INSUNITS`). Opened in a CAD program it is the real size, instead of being fitted to a 4000 by 2700 unit sheet with no unit. See [DXF export](dxf).

---

## 6. Paper sizes and the 10 mm margin

In a millimetre project, picking a paper size (A3, A4...) for a folio in its properties converts millimetres to pixels at the project's scale, so a printed folio matches the paper. The folio, title block included, is the **sheet less 10 mm on every edge**. A3 landscape becomes 400 x 277 mm, so printed centred the frame is 10 mm in from the paper edge. ISO 5457 asks for 10 mm, and 20 mm on the filing edge; 10 mm all round keeps the frame even.

- Only a paper size you pick again recalculates columns and rows. Folios already in the project are not touched.
- The frame does not land exactly on the 10 px grid. At 1:1 that is harmless, so the cells are not snapped to it.
- A printer whose margin is wider than 10 mm splits such a folio over pages, like any folio larger than its printable area.
- Projects drawn in pixels keep the whole sheet.

---

## 7. Widths, text heights and dimensions in mm

| What | In a millimetre project |
|---|---|
| **Wire width** | In the wire's properties the width is shown and typed in **mm**, with a list of **ISO 128-20** presets: 0.18, 0.25, 0.35, 0.5, 0.7 and 1.0 mm. The pixel value is still what is stored, so files stay readable by older versions. |
| **Thin lines of symbols** | The **thin** weight is drawn as 0.18 mm, on screen and on paper, instead of one device pixel (which is 0.04 mm on a 600 dpi printer). **Big** stays 5 px, which is 1.25 mm at M = 2.5. The symbol editor is unchanged. |
| **Text height** | The size boxes of independent texts, wire texts and the symbol text table show the **capital height h in mm** (ISO 3098) instead of points. The default 9 pt text is about 2.1 mm high; 2.5 mm is about 10.9 pt. Wire texts keep whole points. The default wire pages of the project and of the application stay in points. |
| **Dimensions** | A dimension measures at the project's scale: at M = 2.5 mm, 4 px are 1 mm. |

### Sheet shape widths in mm

> **Status: pending.** Everything in this section describes
> [PR #2106](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2106),
> not yet merged. Nothing here works until that lands — check the PR
> before trying any of this against your own build. This section will drop
> this notice once it does.

Lines, rectangles, ellipses and polygons drawn on a folio take their width the same way as wires:

- In the shape's properties the width is shown and typed in **mm**, with the same **ISO 128-20** preset list next to it: 0.18, 0.25, 0.35, 0.5, 0.7 and 1.0 mm. Picking a preset fills the box; the list then goes back to **Preset**.
- The smallest width is **0.1 mm**, for shapes and wires alike. (A width of 0 would draw a hairline one screen pixel wide at any zoom.)
- With several shapes of different widths selected, the box shows **Various**. Changing something else, such as the colour, leaves each shape's width as it was; typing a width sets it on all of them.
- What is stored is still the width in pixels, so the file stays readable by older versions.

![The width box of a rectangle at M = 5 showing 0.50 mm, with the Preset list open: 0.18, 0.25, 0.35, 0.50, 0.70 and 1.00 mm](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/drawing-to-scale-shape-width-presets.png)

In a project drawn in pixels the shape width box is unchanged.

### Symbol line weights at ISO widths

> **Status: pending.** Everything in this section describes
> [PR #2107](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2107),
> not yet merged. Nothing here works until that lands — check the PR
> before trying any of this against your own build. This section will drop
> this notice once it does.

Symbols are drawn with five line weights. In a millimetre project **thin** is 0.18 mm (see the table above); the others are pixel widths, so what they measure on paper depends on M:

| Weight (symbol editor) | As before | At M = 2.5 | At M = 5 | With **Symbol lines at ISO widths** |
|---|---|---|---|---|
| Normal | 1 px | 0.25 mm | 0.5 mm | **0.25 mm** |
| Strong | 2 px | 0.5 mm | 1.0 mm | **0.5 mm** |
| High | 5 px | 1.25 mm | 2.5 mm | **1.0 mm** |

To draw them at the ISO 128-20 widths whatever M is, open **Project → Project properties**, page **General**, and tick **Symbol lines at ISO widths (0.25 / 0.5 / 1.0 mm)** under **Drawing scale**. Strong is then twice Normal, as ISO 128-20 asks.

![Project properties, General page: Drawing scale Millimetres, Module M, and the Symbol lines at ISO widths checkbox with its tooltip](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/drawing-to-scale-symbol-iso-widths-option.png)

![A motor symbol at M = 5 with Symbol lines at ISO widths off (left, Normal lines 0.5 mm) and on (right, 0.25 mm)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/drawing-to-scale-symbol-weights-off-on.png)

- The box can only be ticked when the drawing scale is **Millimetres**. It is **off** by default, so an existing millimetre project looks as it did.
- Ticking or clearing it redraws every symbol of the project at once.
- It is saved in the project only when it is on.
- Zoomed far out, the weights keep 1, 2 and 5 screen pixels so that outlines do not fade.
- The symbol editor is unchanged: it draws without a project scale.

---

## 8. The two new checks

**Project → Check project** opens the **Check** panel (see [Project languages and checks](project_languages_and_checks#4-the-check-panel)). In a millimetre project it lists two more checks, **on by default**:

| Check | Finds | Example finding |
|---|---|---|
| **Wire clearances** | Parallel wires of a folio closer than **1 M** where they run side by side, or closer than **2 M** where a text runs between them (IEC 61082-1, 7.1.3.4). | `L1 and L2 are 1.5 mm apart, less than 1 M (2.5 mm)` |
| **Texts on wires** | A wire's text or a free text that crosses a wire other than its own (IEC 61082-1, 7.1.3.5). | `Text "24V" crosses L2` |

- The distances in the findings are given in mm, for the project's M. The limits themselves are always 10 px and 20 px, because a grid step is M whatever M is.
- Double-click a finding to go to the wires or the text, like any other check.
- A folio and a check report **at most 200 findings**; a last finding then says how many were left out.
- A wire number over a wire of its own potential is not reported. A text over another potential is reported once, however many of its wires it crosses.
- In a project drawn in pixels both checks are off. They can be switched on or off per project like the others, see [Check settings of a project](project_languages_and_checks#7-check-settings-of-a-project).

### Twice the text height between wires

> **Status: pending.** Everything in this section describes
> [PR #2109](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2109),
> not yet merged. Nothing here works until that lands — check the PR
> before trying any of this against your own build. This section will drop
> this notice once it does.

IEC 61082-1 (7.1.3.4) asks, where a text is placed between two parallel wires, for **at least twice the height of the text, and not less than 2 M**. The **Wire clearances** check above asks 2 M; with this change it asks the larger of the two:

| Text between the wires | Capital height h | 2 × h | The check asks (M = 2.5 mm) |
|---|---|---|---|
| Default 9 pt | about 2.1 mm | about 4.1 mm | 2 M = 5.0 mm, as before |
| 14 pt | about 3.2 mm | about 6.4 mm | 6.4 mm |
| 18 pt | about 4.1 mm | about 8.3 mm | 8.3 mm |

- h is the capital height (ISO 3098) of the **tallest** text between the two wires, over the stretch where they run side by side. Words set larger inside a free text count at their own size.
- When 2 × h is the limit, the finding says so: `Wire and Wire are 5.0 mm apart with a text between them, less than twice its height (6.4 mm)`. If the two numbers would read the same to 0.1 mm, both are given to 0.01 mm.
- When 2 M is the limit the finding reads as before, and findings you accepted stay accepted.
- In mm the heights grow with M, like every other length: the 18 pt text asks 16.5 mm at M = 5.

![A 14 pt text "400 V" between two bus wires 2 M (5.0 mm) apart, the two wires selected from the finding](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/drawing-to-scale-clearance-text-between.png)

![The Wire clearances group of the Check panel with the finding: Wire and Wire are 5.0 mm apart with a text between them, less than twice its height (6.4 mm)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/drawing-to-scale-clearance-text-height-finding.png)

### Line widths check

> **Status: pending.** Everything in this section describes
> [PR #2108](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2108),
> not yet merged. Nothing here works until that lands — check the PR
> before trying any of this against your own build. This section will drop
> this notice once it does.

A third check, **Line widths**, is listed in a millimetre project and not offered in a project drawn in pixels. It looks at the widths of the **wires** and the **sheet shapes** of each folio, and reports; it never changes the drawing.

| Finds | Example finding |
|---|---|
| A width that is not in the ISO 128-20 series 0.13, 0.18, 0.25, 0.35, 0.5, 0.7, 1.0, 1.4, 2.0 mm (within 0.01 mm). | `Wire width 0.30 mm is not an ISO 128-20 width` |
| Two widths used on one folio that are closer than 2:1. | `Line widths 0.25 mm and 0.35 mm: thick lines must be at least twice thin ones (ISO 128-20)` |

![The Check panel with the Line widths findings for a 0.30 mm rectangle next to 0.50 mm wires: the off-series width, and the pair closer than 2:1 with its wires listed](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/drawing-to-scale-line-widths-check.png)

- The series grows in rounded steps of about √2, so two widths **of the series** count as 2:1 when they are two steps apart: 0.18 with 0.35, 0.25 with 0.5 and 0.13 with 0.25 are fine; 0.25 with 0.35 is not. A width off the series needs a real 2:1.
- Each folio gets at most one 2:1 finding, for its closest pair. Fix that pair and run the check again to see the next one.
- A wire is taken at the width it is drawn at: the width of its potential type when the type sets the look.
- Shapes are skipped when they are not printed: on a hidden or non-printable layer, of a hidden kind, or a cabinet-layout surface or duct. The lines inside symbols are not looked at.
- Accepting a finding on one folio does not hide the same finding on another. A shape from a file saved before shapes had an identity gets a new one at each load, so a finding accepted on it can come back after the project is reopened.

---

## 9. Existing projects

- A project that does not choose **Millimetres** opens, prints and exports exactly as before. Setting the scale saves a new project property; leaving it off saves nothing.
- Opened in an older QElectroTech, a millimetre project still works: the setting is ignored, so it prints fit-to-page as it always did.
- Dimensions of a pixel project keep their old measure, so no drawn dimension changes its value.
- One fix reaches every project: a dimension whose text sits off its line is now selected where the text is drawn, not at the middle of the line.

---

## 10. Limits

- **No undo.** Changing the scale or M in Project properties cannot be undone, like the other settings of that page.
- **Stored values are not rescaled.** Changing M changes what the drawing measures on paper, not the drawing.
- **DXF still declares AutoCAD R10**, which is older than the millimetre unit, so a strict reader may ignore the unit.
- **The sheet margin is 10 mm all round**, not 20 mm on the filing edge.
- **Metric only.** There are no inch modules for NFPA projects.
- **Text recording unchanged.** Text is still recorded at 96 dpi, and a text size is kept as points.
- **The terminal strip's realistic view** keeps its own stored scale (4 px per mm by default).
- The cells of a folio are not snapped to the grid.

---

## See also

- **[Printing and export](printing_and_export)** - the print window and PDF export
- **[Project languages and checks](project_languages_and_checks)** - the Check panel
- **[Grid and element size](grid_and_element_size)** - the grid the module is built on
- **[DXF export](dxf)** - DXF settings
- **[CLI reference](cli_reference)** - `--export-pdf`
- **[Conductors](conductors)** - wire properties

> Checked against build `5b248823d` on 2026-12-07 (section Twice the text height between wires: by hand on `affuteuse_250h.qet` at M = 2.5 with a 14 pt text between the bus wires of sheet 2, on the PR #2109 branch, where the screenshots were taken; ctest `tst_clearancecheck`, full suite 376/376). Earlier: checked against build `22fabe8a7` on 2026-12-07 (sections Sheet shape widths in mm, Symbol line weights at ISO widths and Line widths check: by hand on `affuteuse_250h.qet` at M = 5 on the PR #2108 branch, where the screenshots were taken: the presets and the 0.1 mm minimum of a rectangle, the option greyed in pixels and redrawing the symbols when ticked, and the two Line widths findings; ctest `tst_shapewidthmm`, `tst_symbolweightsmm` and `tst_linewidthcheck`, full suite 379/379 on `20bfe628b`). Earlier: checked against build `3a06a1c6d` on 2026-12-01 (by hand): the Drawing scale setting and
> the to-scale options of the print window. Printed and exported output and the two
> checks are taken from the program source.

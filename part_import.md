# Importing manufacturer parts

Manufacturers publish the data of their parts in several formats: EPLAN Data
Portal packages, EPLAN part files, plain DXF and DWG drawings, Asset
Administration Shell packages and whole-catalogue macro packages. The **Part
import** menu turns any of them into **elements of a collection**, filed by
manufacturer, category and type, so that the part is in your element panel and
your parts lists with its terminals, order number and description already
filled in.

This page covers the menu **Part import** and the command-line option
`--import-eplan`. It extends the older [EPLAN part import](edz_import) (a single
`.edz` through the right-click menu of a collection folder) and is not about
[whole projects from other CAD programs](importing_projects), which become
editable projects, not parts.

> **QElectroTech ships no manufacturer data and downloads nothing.** You bring
> the file, and you are responsible for the terms of use of its source. Every
> dialog asks you to confirm this before **Import** is enabled.

Source: `sources/import/eplandxf/`, `sources/import/aasx/`,
`sources/import/macropackage/`, `sources/import/elementfingerprint.*`,
`sources/import/plcchannels.*`.

---

## 1. The Part import menu

The editor has a top-level menu **Part import**, between **Display** and
**Cabinet layout** in the menu bar, with two entries:

| Entry | Takes |
|---|---|
| **Import part...** | one part: a ZIP package, an `.edz`, a DXF, a DWG or an `.aasx` (the dialog tells the kind by the file); a file or an unpacked package folder can also be dropped onto it |
| **From a manufacturer macro package (ZIP)...** | a manufacturer's whole macro download, searched and imported by type (section 7) |

![The Part import menu with its two entries](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/part-import-menu.png)

## 2. The Import part dialog (PR [#2025](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2025))

**Part import > Import part...** opens a file dialog at once. For an `.edz` the dialog only collects the file, the folder and the terms tick; **Import** then opens the **Import EPLAN parts** dialog ([EPLAN part import](edz_import) section 2) where the rest is chosen (PR [#2161](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2161), commit `9617619d4`). Choose the file
(filter **Parts**: `*.zip *.edz *.dxf *.dwg *.aasx`). If you cancel it, the
import dialog stays open and offers **Change...** (a file) and **Folder...**
(an unpacked Data Portal package, which a file dialog cannot pick).

![The Import part dialog with a part from the EPLAN Data Portal chosen](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/part-import-dialog.png)

| Field | Meaning |
|---|---|
| **Source** | the file or folder; read-only, set with **Change...**, **Folder...** or by dropping |
| **Manufacturer** | filled in from the file; editable for a single `.edz`, DXF or DWG, read-only for a package and an `.aasx`, which name it themselves |
| **Category** | the second folder level. Empty: the product group of a Data Portal package, otherwise `General` |
| **Type** | the third folder level, normally the part's type number. A package holding several articles lists them all and gives each its own folder |
| **Part data (.edz, .wspak)** | optional, only for a DXF (an `.edz` with the order number and description) or a DWG (a WSCAD Universe `.wspak`). For a DWG, a `.wspak` lying next to it is picked up by itself |
| **Import into** | **User collection**, **Company collection**, or **Other folder...** (any folder; it is remembered) |
| **Also reproduce the manufacturer's drawing (DXF, macro)** | off by default, see below |
| **I have read this and take the responsibility.** | must be ticked; until then **Import** stays disabled and the line **Still missing:** names what is left |

**What you get by default: the technical data, with a generic symbol** (for an `.edz` the choice is made in the dialog that opens, see section 3). Unless
you tick **Also reproduce the manufacturer's drawing (DXF, macro)**, QElectroTech
takes over only the facts (manufacturer, order and type number, description,
terminals with their descriptions, PLC channels) and draws its own plain symbol
with the terminals on it, like the [EPLAN part import](edz_import) does. Views
that have no terminals (overview and panel-layout drawings) are skipped and
named in the message after the import.

![The user collection after importing an .edz part: IFM > General > the part's type folder, with its generic symbols](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/part-import-collection.png)

A part can give many elements: the IFM AL1422 part used for the picture above
gave 25 (a generic element from the part data plus one generic symbol per
schematic variant of its macro), listed with the other messages in the dialog
that reports the result. The collection panel reloads by itself afterwards.

Ticking the box reproduces the manufacturer's own drawing as well and shows a
red warning: the drawings are protected works of their owner, so reproduce them
only where the terms of use of the source allow it, and do not redistribute or
publish the elements made from them.

## 3. What each file kind gives you

| File | Without the drawing option | With **Also reproduce the manufacturer's drawing** |
|---|---|---|
| **EPLAN Data Portal DXF package** (`MAC_<part>.zip`, or the unpacked folder) | part data from `commercialdata.csv` (manufacturer, order and type number, description, product group). One generic element per multi-line schematic variant of each article | every DXF variant of every article becomes an element: multi-line schematic, single-line, overview and panel layout |
| **A single EPLAN DXF** (e.g. a manufacturer download) | connection points are recognised by the EPLAN attribute tags, drawn as a generic symbol. A DXF without connection points is refused | the DXF drawing. EPLAN black-box frames (one per part of a multi-part device) give one element per frame, named after what its terminals do; a drawing without terminals is imported as a panel layout |
| **An EPLAN part (`.edz`)** | opens the **Import EPLAN parts** dialog of the [EPLAN part import](edz_import) for the file: you choose the parts and the variants (multi-line, overview, single-line, panel layout) and see a preview. That dialog has its own **Reproduce the manufacturer's drawings** box, **ticked** at first; the box of this dialog does not apply to an `.edz` | the same dialog; with its box ticked the macro's variants are drawn as the manufacturer draws them, macro pictures become picture parts, and the 2D panel layout and the product picture are made |
| **AutoCAD DWG** (e.g. WSCAD Universe "Download DWG") | the terminals found in the drawing as a generic symbol; a DWG without terminals is refused | the drawing itself; one without terminals is imported as a graphic ("Panel layout") |
| **Asset Administration Shell (`.aasx`)** | the part data only, see section 5 | see section 5 |

Things that apply to all of them:

- Elements go to `<collection>/<manufacturer>/<category>/<type>/`, and every
  folder level gets its `qet_directory` so it shows with a proper name in the
  panel.
- The device tag (`-K`, `-A`...) becomes the label of the element.
- Every empty EPLAN text field (PLC address, symbolic address, function text)
  becomes a user text of its own; symbols without such fields get one function
  text per terminal.
- Terminals land on the 10 px grid.
- A DWG is read on WSCAD's 5 mm grid (5 mm becomes 10 px) so its terminals also
  sit on the QElectroTech grid. The DWG reader takes the block inserted in model
  space with its nested blocks (lines, polylines, circles, arcs, ellipses,
  solids, texts); it finds a connection point as a short stub starting on the
  device frame and pointing outwards, named after the text beside it.

### PLC channel tables

A PLC module gets its channel table, so that a generic PLC channel can be put on
any of its channels. The table is built from the connection descriptions next to
the terminals (`DI0`, `DQ1`, `AI2`... and the reference terminal after each), or
from the PLC properties of the EPLAN macro. For a macro package it is built from
the function definitions of the part data (DI, DQ, AI, AQ).

## 4. Importing again (re-import safety)

Importing the same part twice is safe. Every imported element carries a
fingerprint of its own content (hidden element information `import_hash`, a
SHA-256 over the definition).

| Situation | What a later import does |
|---|---|
| The file is still as the import wrote it | overwritten with the new result |
| You edited the element since | kept, and named in the messages |
| The file was not written by the import (no fingerprint) | kept |
| Forced (`--force`, command line only) | overwritten, but it keeps its uuid, names, element information and the uuids of its terminals, so symbols already placed in projects stay connected after **Update element** |

This dialog has no force option; to overwrite edited elements use the command
line. The **Import EPLAN parts** dialog that opens for an `.edz` has one: **Also overwrite elements edited since an earlier import**. A macro package import works differently, see section 7.

## 5. Asset Administration Shell packages (`.aasx`) (PR [#2027](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2027))

An `.aasx` (IEC 63278, the "digital twin" that manufacturers increasingly
publish with a product) is a ZIP whose files describe the product. QElectroTech
reads it as AAS metamodel 2.0 or 3.0, in XML or JSON. When you choose one, the
dialog gets a group **Asset Administration Shell package** that shows the
license information the package states (or says that it states none), and
fills in manufacturer and type from the **Digital Nameplate** (IDTA 02006).

| Always | Only on request |
|---|---|
| The part data of the Digital Nameplate (manufacturer, order number, type, designation) and a JSON summary of all submodels and the license information, written to `manufacturer_data/<manufacturer>/<order>/aasx.json` | **Build the element from the EPLAN part, DXF or DWG of the package** (enabled only if the package holds one of those; from an `.edz` first, else a DXF, else a DWG; generic symbol unless the drawing option is ticked) |
| | **Copy the documents and the 3D model (data sheets, manuals, pictures, STEP)**: the STEP model goes to `3D/<manufacturer>/<order>.stp`, every other file to `manufacturer_data/<manufacturer>/<order>/` |

Both boxes are off by default, because the files are the manufacturer's
documents. The folders `manufacturer_data` and `3D` are created **next to the
collection folder** you import into (in its parent folder), not inside it. The
long manufacturer name is shortened to a folder name ("Phoenix Contact GmbH &
Co. KG" becomes "Phoenix Contact"). An existing STEP model or document is kept
unless the import is forced. A package whose nameplate names no manufacturer or
no order or type number is refused.

## 6. DWG files and WSCAD Universe (PR [#2026](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2026))

WSCAD Universe hands out part libraries for "other E-CAD programs" as a DWG
(**Download DWG**) together with a `.wspak` package. Put both in the same
folder and choose the DWG: the dialog picks the `.wspak` up by itself and takes
manufacturer, order and type number and name from its `Data/part.json`. Without
a `.wspak`, type the manufacturer and type yourself; the type then starts as the
file name.

Only the DWG versions R2004 to R2018 are read; the reader is written after the
public Open Design Specification for .dwg files.

## 7. Manufacturer macro packages (PR [#2028](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2028))

Some manufacturers are not in the EPLAN Data Portal and offer all their EPLAN
macros as one download instead, for example Beckhoff (the ZIP "EPLAN macros from
2.7" under *Documentation and downloads > Macros* on any product page; it needs
a myBeckhoff login). The ZIP holds the window macros (`*.ema`) sorted by product
family, and the article data as EPLAN parts-management XML (the format of the
`part.xml` of an `.edz`).

Choose **Part import > From a manufacturer macro package (ZIP)...**:

1. **Choose ZIP...** (or **Folder...** for an unpacked package). The package is
   remembered for next time; its index is cached until the ZIP changes.
2. Type in **Search:** a type, an order number or text (for example `EL1809`).
   The table lists **Type**, **Description** and **Category**, at most 500
   rows at a time (the count line tells you to narrow the search).
3. Pick **Import into** (user or company collection), tick the terms box, then
   **Import selected** (or double-click a row) or **Import all**.

Each article gives the generic element made from its part data and one element
per variant of its macro, named after representation, connection points and
variant, for example `EL3064 Schematic I1-GND (A1)`. A PLC card gets its channel
table from the function definitions of its part data. This dialog always
imports generic symbols; only the command line can reproduce the manufacturer's
drawing here.

**An article whose type folder already exists is left as it is**, so a newer
package only adds what is new. To import a type again, delete its folder. (This
differs from section 4: the fingerprint and `--force` do not apply to macro
packages.)

### The Manufacturer packages tab

Once a package has been chosen, the elements panel gets a tab **Manufacturer
packages** that lists it as manufacturer > product family > type, without
importing anything. Grey entries are not converted yet; **double-click** a type
to convert it into the **company collection**, where it is then shown.

## 8. Command line

```bash
qelectrotech --import-eplan <package.zip | folder | file.dxf | file.edz | file.dwg | file.aasx> <collection_dir> [options]
qelectrotech --import-eplan <collection_dir> --macro-package <zip | folder> (--type T [--type T2 ...] | --all) [options]
```

| Option | Meaning |
|---|---|
| `--category C` | category folder (default `General`; a Data Portal package and a macro package use their own product group when it is not given) |
| `--manufacturer M --type T` | required for a single `.edz` or DXF (a DWG may take them from its `.wspak` instead); with `--macro-package`, `--type` is the article to import and may be repeated |
| `--edz part.edz` | DXF only: part data for the element |
| `--wspak part.wspak` | DWG only: WSCAD Universe part data |
| `--manufacturer-graphics` | also reproduce the manufacturer's drawing; prints a warning about the terms of use. Off: generic symbols |
| `--aasx-element` | `.aasx`: also build the element from its EDZ, DXF or DWG |
| `--aasx-files` | `.aasx`: also copy its documents and STEP model |
| `--force` | overwrite elements edited since their import (section 4) |
| `--macro-package <zip \| folder>` | import from a manufacturer macro package; the collection folder is the only other argument |
| `--all` | with `--macro-package`: every article of the package |

Elements written are listed on standard output, one `->` line each; elements
kept because they were edited are counted, with a reminder that `--force`
overwrites them. The exit code is 0 on success, 1 on an import error and 2 on a
usage error.

```bash
# a Data Portal package into a collection folder
qelectrotech --import-eplan MAC_IFM_AL1422.zip ~/qet/elements --category PLC

# a part file; manufacturer and type are required
qelectrotech --import-eplan part.edz ~/qet/elements --manufacturer ifm --type AL1422

# a WSCAD Universe DWG with its part data
qelectrotech --import-eplan part.dwg ~/qet/elements --wspak part.wspak

# an AASX: nameplate, plus the element and the files
qelectrotech --import-eplan part.aasx ~/qet/elements --aasx-element --aasx-files

# two types out of a manufacturer macro package
qelectrotech --import-eplan ~/qet/elements --macro-package TcEplan.zip --type EL1809 --type EL3064
```

## 9. Limitations

- Only ASCII DXF (as EPLAN exports it); binary DXF is refused.
- `.edz` files are read with the existing 7-Zip reader, so zip-format `.edz`
  packages are still not supported (see [EPLAN part import](edz_import)).
- DWG: versions R2004 to R2018 only; R2000 and older are refused. Splines,
  hatches and other objects the reader does not decode are left out. Terminals
  are found the way WSCAD draws connection stubs; drawings from other sources
  may come without terminals.
- Of an EPLAN macro, the multi-line and single-line schematic variants, the
  overview and the 2D panel layout are taken (the last two and single-line only
  with the drawing option). Pictures (logos) and other object kinds are left out
  and listed in the import messages. Representation types other than those four
  are skipped in a macro package.
- Texts in several languages are read in German, else English, else the first
  one given (an AASX: English, else German, else the first).
- Of an AASX's submodels only the Digital Nameplate becomes part data; the rest
  stays in the JSON summary.
- The imported symbols are the manufacturer's data in your collection: do not
  commit or publish them unless the source allows it.

---

See also: **[Importing EPLAN parts (.edz)](edz_import)** ·
**[Importing projects from other CAD programs](importing_projects)** ·
**[Linking elements](element_linking)** ·
**[The project database](project_database)**

> Checked against upstream master `98d04e2a9` on 2026-12-14 for the `.edz` rows only: in **Part import > Import part...** a made-up `.edz` was chosen, the terms ticked and **Import** pressed; the **Import EPLAN parts** dialog opened. The rest of the page is as checked above.

> Checked against build `7d5728e20` on 2026-12-05 (by hand): the **Part import** menu was opened, and
> the **Import part...** dialog was filled with a real EPLAN part (`.edz`) and run into the user
> collection (25 generic elements appeared under manufacturer / category / type, with the default
> options). The Data Portal package, single DXF, DWG, `.aasx` and macro package paths, the
> command-line options and the re-import rules are taken from the program source (menu and dialog
> labels, `cli_export.cpp`, `eplanpartimporter.cpp`) and the four pull requests, not run here.

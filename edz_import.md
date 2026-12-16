# Importing EPLAN parts (`.edz`)

QET can import a part from the **EPLAN Data Portal** — the de-facto parts
catalogue for electrical CAD (ifm, Phoenix Contact, Siemens, Rittal,
Weidmüller, Schneider and others) — directly into an elements collection.
Portal parts ship as `.edz` files; this feature reads the factual data out of
one and generates a QET element from it.

> **Since 12 December 2026** an `.edz` can also give the manufacturer's own
> drawings (variants of the macro, pictures), not only a generic symbol
> ([PR #2161](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2161)).
> That is a choice in the import dialog, with a warning about the terms of use
> (§2). With it off, the result is still a working, correctly labelled element
> with the right terminals. **Since 16 December 2026** the dialog is stricter
> ([PR #2170](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2170)):
> you must tick the terms box before **Import** works, and the drawings and the
> product picture are off every time the dialog opens.

Source: `sources/import/edz/` and `sources/import/eplandxf/` — the module carries
its own developer README, which this page is based on.

---

## 1. Using it

Right-click a **writable** collection folder in the elements panel →
**Import an EPLAN part (.edz)…** → choose one or more files. The
**Import EPLAN parts** dialog opens (§2). The elements are written into that
folder and the panel reloads.

The same dialog opens from **Part import > Import part...** when the file you
choose is an `.edz` (§2, last paragraph).

Both **7-Zip** `.edz` files and **zipped** ones (`PK\x03\x04`, as some manufacturers
ship them) are read. Only the files the chosen options need are unpacked, with a
size limit, and a path that climbs out of the archive is refused: the 3D macros
and PDFs of a package (several hundred MB) are not unpacked unless the panel
layout asks for the 3D macro, and the PDFs never.

---

## 2. The Import EPLAN parts dialog

![The Import EPLAN parts dialog on a made-up package of two parts: the tree of parts at the top left, the options below it, and the elements the import will make as thumbnails on the right](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/edz-import-dialog.png)

(The package in the picture is made up for this page; no manufacturer drawing is shown.)

**The tree.** One row per file with its manufacturer and type (double-click either to edit them: they name the folders), and one row below it per **part** of the package (a PLC with its expansion cards gives each card its own part), with what it carries in **Content**: macros, 3D macros, the picture and the documents (named, never copied). Untick a part not to import it. **Add files…** and **Add a folder…** (every `.edz` of the folder and its subfolders) add more files; **Remove** takes a file out. A file that cannot be read is named in a message.

**Elements to make.**

| Box | Default | Makes |
|---|---|---|
| **Multi-line schematic** | on | one element per multi-line variant of each macro |
| **Overview** | on | the overview variants. Not wired: its connection points become texts. Needs the drawings box below (greyed while it is off) |
| **Single-line** | off | the single-line variants |
| **Panel layout** | on | the 2D panel layout; a layout of **more than 500 parts** becomes one transparent picture at the article's size. Needs the drawings box (greyed while it is off) |
| **Product picture (reduced to 1024 px)** | off, every time | the manufacturer's product photo as an element of its own. It has its own warning and does not need the drawings box |
| **A device split over several symbols also as one element** | off | a module drawn as two symbols (A1–A9 and B1–B9) also as one element with all parts side by side |
| **Into subfolders manufacturer / category / type** | on | `<manufacturer>/<category>/<type>` below the folder; **Category** defaults to `General` |

**Reproduce the manufacturer's drawings (macros).** Off every time the dialog opens; the choice is no longer remembered, so you turn it on knowingly each time. Unticked, you get only generic symbols from the part data, and **Overview** and **Panel layout** are greyed. Ticked, the macro's own drawing is taken: EPLAN's text sizes, the black box frames dashed, the terminals moved onto the edge of the box they face. A red warning appears while it is ticked: the drawings are protected works of their owner; reproduce them only where the source's terms of use allow it, and do not redistribute or publish the elements.

**Product picture (reduced to 1024 px).** Also off every time, with a red warning of its own when ticked (the picture is the manufacturer's photograph or rendering). It is independent of the drawings box: you can take the picture without the macros.

**The terms.** Below the two boxes the dialog shows the terms: manufacturer data (from the EPLAN Data Portal, a manufacturer's website or any other source) is subject to the terms of use of that source; you are responsible for complying with them; the elements imported from it must not be redistributed or published unless the source allows it; QElectroTech ships no manufacturer data. The words are the same as in **Part import > Import part...**. **Import** stays greyed until at least one part is ticked **and** you have ticked **I have read this and take the responsibility.** (The box is also off each time the dialog opens; **Preview** needs no tick.)

![The Import EPLAN parts dialog with the drawings box and the product picture box ticked and their red warnings showing, the terms text and the unticked terms box below](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/edz-import-terms.png)

**Pictures in a macro** (a logo or photo the macro carries) become **picture parts** of the element (see [the element editor](element_editor) section 12b); the product photo is its own element.

**Also overwrite elements edited since an earlier import.** Off: an element you edited since, or that was not made by an import, is kept as it is and the report counts them. See [Part import](part_import) section 4 for the fingerprint rule. On: they are overwritten.

**Preview** builds what the import would make into a temporary folder and shows each element as a thumbnail with its name (double-click: the element in full size). **Import** writes the elements and shows the **EPLAN import report** (**Save…** keeps it as a text file). A change to any option clears the preview.

**Part import.** **Part import > Import part...** on an `.edz` (commit `9617619d4`) now asks for the same source and the **I have read this and take the responsibility.** tick as for any part, then, on **Import**, opens this dialog for that file, with the folder you chose under **Import into**. The old way (one generic symbol, no choice of variants) is gone for an `.edz`; the **Also reproduce the manufacturer's drawing** box of the Part import dialog no longer matters for it, the box of this dialog does. Category and options are asked here, and so are the drawings, product picture and terms boxes of this dialog.

---

## 3. What is imported

A `.edz` is an archive with a manifest, one `part.xml` per part, EPLAN macros (`.ema`), a product image and documents. Per part QET reads:

| From the `.edz` | Becomes |
|---|---|
| Each `<functiontemplate>` with a physical connection | a terminal of the generic element |
| Pin designation (e.g. `1`, `PE`) | the terminal's label |
| Manufacturer | `manufacturer` element-information field |
| Order number | `manufacturer_reference` |
| Description (`DESCR1`) | `designation` |
| Comment (`DESCR2`) | `comment` |
| `<name lang="xx">`, one per language the part provides | a localized element name |
| the macro's variants | schematic, single-line and overview elements, and the panel layout |
| a PLC part's channels | the PLC channel table (only product group 26, or none; drives are no longer made PLC modules) |

Those information fields are the ones the BOM/nomenclature already reads — see **[The project database](project_database)**.

Pins are grouped and sorted by their functional block, then by designation: power/terminal connections carrying a `terminalNr` are grouped by that; others fall back to their `functiondefinition`.

**The generic symbol** is a plain body rectangle with one terminal per pin; it is made for every part and is the only result when the drawings box is off. It is enough to wire the part and get it into a BOM. To redraw it, open the element in the **[element editor](element_editor)**; terminals, labels and information are already correct.

---

## 4. A note on where the data comes from

`.edz` files are downloaded from the EPLAN Data Portal (`data.eplan.com`),
operated by EPLAN Software & Service GmbH & Co. KG. The Data Portal's own
Terms of Use restrict use of downloaded data to EPLAN products.

**QET does not endorse or encourage violating those terms.** Whether using a
given `.edz` outside EPLAN products is permitted depends on your agreement
with EPLAN and the part's manufacturer — QET has no part in that agreement and
cannot answer it for you. If in doubt, ask EPLAN or the manufacturer directly.

What QET's reader itself does: by default it parses only the portable, factual part data
— pin designations, order numbers, manufacturer names. The manufacturer's drawings and
pictures are reproduced only when you tick *Reproduce the manufacturer's drawings (macros)* or *Product picture*, each of which shows its warning (section 2), and the import only runs after you have ticked *I have read this and take the responsibility.* The terms of use are left to you. The report that follows an import says that the elements are for your own projects and must not be added to the QElectroTech collection or redistributed. That is a description of what
the code does, not legal advice about your specific situation.

---

## 4b. Command line

`qelectrotech --import-eplan part.edz <collection_dir> --manufacturer M --type T`, with `--part KEY` (repeatable, only this part), `--overview`, `--single-line`, `--no-panel-layout`, `--product-picture`, `--merge-split`, `--manufacturer-graphics` and `--force`. On the command line the drawings stay **off** unless `--manufacturer-graphics` is given. `--product-picture` works on its own, without `--manufacturer-graphics`; it prints its own warning about the picture's terms of use, as `--manufacturer-graphics` does for the drawings. See [Part import](part_import) section 8.

## 5. How it fits together

| File | Role |
|---|---|
| `edzarchive.*` | extracts the chosen files of the `.edz` to a temp directory |
| `edzsevenzip.*` | 7-Zip extraction via a bundled, decode-only LZMA SDK — no external 7-Zip install needed |
| `edzpart.*` | parses `part.xml` into the portable model in the table above |
| `edzelementbuilder.*` | builds the generic `.elmt` from that model |
| `edzpackage.*` | reads the manifest (the parts of a package and their files) without unpacking |
| `edzimportdialog.*` | the **Import EPLAN parts** dialog |
| `eplandxf/eplanpartimporter.*`, `eplanmacroreader.*`, `eplanelementbuilder.*` | read the macros and build the elements; shared with Part import |
| `edzimporter.*` | the former one-element import, kept for its API |

The non-UI classes are deliberately decoupled from the widget, so the whole
pipeline is testable headless — `docker compose run --rm qet-edz-fuzz` fuzzes
`EdzImporter::importToDirectory()` directly against a corpus of malformed
`.edz` files under AddressSanitizer/UBSan.

---

See also: **[Linking elements](element_linking)** ·
**[The project database](project_database)** ·
**[Importing projects from other CAD programs](importing_projects)** (whole EPLAN, FluidSIM, sPlan and WSCAD projects; this page covers single parts)

The **[Part import](part_import)** menu (*Part import > Import part...*) takes
this kind of file too, and opens the dialog of section 2 for an `.edz`; together with Data Portal DXF packages, DXF, DWG, `.aasx`
and manufacturer macro packages, and re-imports safely.

> Checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand, a made-up zipped `.edz` (one part, no macros) was chosen in **Part import > Import part...**, which opened the **Import EPLAN parts** dialog: **Reproduce the manufacturer's drawings (macros)**, **Product picture (reduced to 1024 px)** and **I have read this and take the responsibility.** were all unticked on opening, **Import** was greyed, ticking the first two showed their red warnings, and **Overview** and **Panel layout** were ticked but greyed while the drawings box was off. Not run: **Import** itself with the terms ticked, a real manufacturer package, the command line (`--product-picture` without `--manufacturer-graphics` is read from `cli_export.cpp`), the remembered-or-not behaviour across two openings (read from `saveSettings()`, which stores neither box).
> Earlier: checked against upstream master `98d04e2a9` (build-fast of that tree) on 2026-12-14, by hand: a made-up zipped `.edz` of two parts (macros with a logo, a picture) was chosen in **Part import > Import part...**, which opened the **Import EPLAN parts** dialog; **Preview** was run and the thumbnails read. Import itself, the report, the 7-Zip route, the 500-part panel picture, the command-line options and the overwrite rule were not run: they are read from `edzimportdialog.cpp`, `eplanpartimporter.cpp` and `cli_export.cpp`.

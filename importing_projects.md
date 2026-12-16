# Importing projects from other CAD programs

QElectroTech can open a project made in another electrical CAD program and
turn it into an ordinary, editable QElectroTech project (`.qet`). Four
importers exist, all in the **File** menu:

![The File menu with the four import entries](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/importing_projects-file-menu.png)

| Menu entry | Source | What you choose |
|---|---|---|
| **Import EPLAN project (.zw1, .epdz)…** | EPLAN project archive (`.zw1`, the backup EPLAN writes of a project) or EPLAN export archive (`.epdz`, the package EPLAN writes for eVIEW / eBUILD) | one `.zw1` or `.epdz` file |
| **Import FluidSIM circuit (.circ)…** | FluidSIM 6 circuits (pneumatics, hydraulics, electrics, GRAFCET) | one or more `.circ` files |
| **Import sPlan schematic (.spl8)…** | Abacom sPlan 8 schematic | one `.spl8` file |
| **Import WSCAD project…** | WSCAD ELECTRIX / SUITE 6 and later | the project **folder** |

> **This is not the part import.** *Import an EPLAN part (.edz)…* in the
> elements panel brings **one part** from the EPLAN Data Portal into your
> collection — see **[Importing EPLAN parts](edz_import)**. The four importers
> on this page bring a **whole project**: folios, symbols, wires and links.

Three of them (EPLAN, sPlan, WSCAD) first show a
[consent notice](#3-the-consent-notice); FluidSIM does not.

---

## 1. How an import works

All four follow the same steps:

1. Choose the menu entry. For EPLAN, sPlan and WSCAD, read and accept the
   consent notice.
2. Choose the source and where to save the new `.qet`. If that file already
   exists you are asked before it is replaced. If it is open in
   QElectroTech you must close it first.
3. A progress bar (and, for EPLAN, sPlan and WSCAD, an output box) shows the
   steps. **Cancel** stops the import cleanly.
4. When it finishes, the new project opens in QElectroTech.

The translation itself is done by a **Python 3 program** that QElectroTech
starts. It does not write the `.qet` by hand: it starts a hidden copy of
QElectroTech and has *that* make the project, so the result is QElectroTech's
own output. Nothing is sent anywhere; everything runs on your computer.

Every import **draws the project anew** from the data in the source. Symbols
are not copies of the original program's artwork (see
[Where the symbols go](#4-where-the-symbols-go)), and wire routes may differ
from the original.

### What it needs to run

| | EPLAN | FluidSIM | sPlan | WSCAD |
|---|---|---|---|---|
| Python | 3.9 or later | 3.8 or later | 3.10 or later | 3.10 or later |
| Extra Python modules | none required | none | none required | **`cryptography`** (or `pycryptodome`) |
| Optional modules | fontTools, PyMuPDF | none | Pillow (pasted images), PyMuPDF (comparison PDF) | none |
| QElectroTech built with scripting | yes; without it an `.epdz` comes in as page pictures, a `.zw1` cannot be imported | **yes**; without it the menu entry is not there | yes | yes |

- **Python.** QElectroTech looks, in this order, at the path in the
  **Python:** field of the dialog (remembered from the last run), then, on
  Windows, the interpreters the `py` launcher knows (`py -0p`), then
  `python`/`python3` on the `PATH`. The Microsoft Store shortcut under
  `WindowsApps` is skipped because it only opens the Store. Each candidate is
  tried and the first that runs the import program is used; if none does, the
  output box says why. FluidSIM has no dialog and simply tries `py`,
  `python3`, `python` in turn.
- **Windows.** Install Python 3.10 or newer from python.org (tick "Add to
  PATH", or use the `py` launcher). For WSCAD also run
  `py -m pip install cryptography`.
- **Linux.** `python3` is normally already there. For WSCAD install the
  `cryptography` package (`python3-cryptography` on Debian/Ubuntu).
- **macOS.** Install Python 3 (for example with Homebrew) and, for WSCAD,
  `pip3 install cryptography`.
- **Where QElectroTech looks for the import program.** The programs are
  installed with QElectroTech, in its data folder: `eplan_import/`,
  `fluidsim_import/` and `import/` (holding `splan_import/`, `wscad_import/`
  and the shared `qet_sheet/`). The Debian, macOS and Windows installers
  include them since the packaging change of 29 November 2026, and a normal
  `cmake --install` (which is what the AppImage build uses) does the same.
  If the **Import program:** field of the dialog is empty, the program was not
  found: type or browse to the script, or set the environment variable
  `QET_EPLAN_IMPORT`, `QET_FLUIDSIM_IMPORT`, `QET_SPLAN_IMPORT` or
  `QET_WSCAD_IMPORT`. A QElectroTech built in the source tree finds the
  programs in `tools/` by itself.

---

## 2. The four importers compared

| | EPLAN `.zw1` / `.epdz` | FluidSIM `.circ` | sPlan `.spl8` | WSCAD folder |
|---|---|---|---|---|
| Folios | one per EPLAN page, with title, page number, plant `=` and location `+`; a `.zw1` also makes table folios (terminal diagrams, cable overview, parts list) | one per circuit; a LOGO program gets its own folio | one per sheet; sheets without a circuit become documentation folios | one per schematic page (`.wsELD`), with frame, title block and free graphics |
| Symbols | every EPLAN symbol with its own graphics and terminals | every part drawn anew after ISO 1219-1 / IEC 60617 | standard symbols of the common collection; other devices become labelled boxes | every symbol with a device tag, with WSCAD's own graphics and texts |
| Wires | where EPLAN drew them, following the EPLAN corners (`.zw1`: where EPLAN connected two connection points); colour, section, potential | one per wire; T distributors become one net | derived from the drawing, **laid out anew** on the grid | the connection list; colour, section, potential |
| Folio reports | interruption points, paired | no | rails of the same name on different sheets; unnamed arrows | interruption arrows with a target |
| Master/slave | coils / protective devices with their contacts | valve solenoid with valve, relay coil with contacts, also across folios | coil with contacts (by sPlan parent id, else same designator) | coil / master with the contacts of the same designator |
| Part data | article, order number, designation, function text | label and the values shown at the part (`p = 6 bar`, `24 V`) | none (sPlan knows no articles; optional mapping file) | article and manufacturer |
| Written beside the project | `.epdz`: `_devices.csv`, `_connections.csv`, `_3D/`, `_import_report.txt`; `.zw1`: `_import_report.txt` | nothing | `_open_questions.txt` | `_devices.csv`, `_connections.csv`, `_open_questions.txt` |
| Consent notice | yes | no | yes | yes |

### 2.1 EPLAN project (`.zw1`, `.epdz`)

**File > Import EPLAN project (.zw1, .epdz)…** reads two kinds of EPLAN file.
The dialog is titled *Import an EPLAN project*; it looks at the extension of
the file you choose and starts the matching import program. The file chooser
(**Change...**) offers the filters *EPLAN projects* (both extensions), *EPLAN
project archives* (`.zw1`), *EPLAN export archives* (`.epdz`) and *All files*,
and you can also drag a file onto the dialog. The chooser opens by itself the
first time the dialog is shown. Fields: **EPLAN project (.zw1, .epdz):**, **Save as:**,
**Also write a PDF (takes a while on big projects)**, **Keep the parts made
from the EPLAN symbols in the user collection**, **Import program:**,
**Python:**.

![The Import an EPLAN project dialog with its fields for the .zw1 or .epdz file, the target, the PDF and parts-in-collection boxes, the import program and Python](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/importing_projects-eplan-dialog.png)

- A **`.zw1`** is the *project archive* EPLAN writes when it backs a project
  up. It is the file customers and suppliers usually send. It holds the whole
  EPLAN project database, including the symbol library the project uses.
- An **`.epdz`** is the *export archive* EPLAN writes for eVIEW / eBUILD
  (§2.1b below describes what it gives).

Both are 7-Zip packages. QElectroTech unpacks them itself with a bundled
reader, so no 7-Zip install is needed. For a `.zw1` the import program has a
7z reader of its own as a second try, which refuses names that lead out of
the target folder and checks sizes and CRCs; it calls a 7-Zip program only for
packing methods that reader lacks.

**What a `.zw1` becomes in QElectroTech**

- one folio per EPLAN page, with plant `=`, location `+` and the page frame;
- every function as an element made from its symbol in the archive's EPLAN
  symbol library, with its terminals, its device tag and the texts EPLAN shows
  (function texts, connection point designations, technical data);
- conductors where EPLAN connected two connection points, with the potential
  and cable information;
- interruption points as linked **report** arrows;
- coils linked to their contacts (**master** and **slaves**); device boxes and
  PLC boxes as black boxes and PLC channels;
- the other page graphics (lines, rectangles, arcs, texts, form fields) as folio
  graphics;
- terminal diagrams, the cable overview and the parts list as **table folios**.

Beside the project it writes `<name>_import_report.txt`: the records it could
read, what the project holds and what was left out (connections without an end
point, pictures, operations that failed). Intermediate files go to a temporary
folder that is removed at the end. The elements made from the EPLAN symbols live
only in the project; they go to the user collection (`EPLAN_import/ZW1`) only
when you tick **Keep the parts made from the EPLAN symbols in the user
collection**.

Limits of the `.zw1` import:

- It needs the import program and a **Python 3.9 or later** (standard library
  only). A `.zw1` has no picture fallback: without Python, or in a build without
  scripting, the dialog says *A project archive (.zw1) needs the import program
  and a Python 3 that runs it* and stops.
- An archive whose page or function records cannot be read is refused with a
  message before any project is written.
- Which value type each EPLAN property has is learned from sample archives, not
  from EPLAN's own program. An archive of a kind the program has not met may
  therefore come out less complete; the report lists what was left out.
- Text widths come from the Tahoma font file of the computer; without it a mean
  width is used and the report says so.

### 2.1b What an `.epdz` gives

The export archive EPLAN writes for EPLAN eVIEW / eBUILD (a 7-Zip package). What
comes across:

- one folio per EPLAN page, in the order of the archive (the order EPLAN gives
  its pages, main page before sub-pages, not alphabetical);
- every symbol as an element with its own drawn graphics and terminals named
  after EPLAN's connection point designations;
- article, order number, designation and function text as element information;
- conductors between those terminals where EPLAN drew a connection, following
  the corners of the EPLAN line, with colour, cross-section and potential. A
  connection that runs over interruption points passes its colour, section and
  potential name on to the whole potential. Closed paths (boxes and frames) are
  never taken for conductors, and where the connection list says which terminal
  a name belongs to, the list wins over the text next to the point;
- interruption points as linked **report** arrows (next / previous report);
- coils and protective devices as **masters** linked to their contacts
  (**slaves**);
- the page frame, title block, structure and location boxes and the other
  drawing as folio graphics. Dash-dot lines stay dash-dot; texts keep their
  alignment (centred, right-aligned), their size as EPLAN exported it, and
  their bold, italic, underline and colour (blue device tags, red wire colour
  texts and so on); the graphics of a block are drawn where the block is
  placed. EPLAN's frame has its own column and row
  numbering, so QElectroTech's column and row headers are switched off on every
  folio, and each report arrow's own label is left empty because EPLAN's page
  text beside the arrow already names its target.

A damaged page (a cut-off path, a circle without radius, a page that is no XML)
is left out with a message and counted in the report; the other pages are still
imported. An archive without its `manifest.db` is refused with a message.

Written beside the project (anew on every import):
`<name>_devices.csv`, `<name>_connections.csv`, the folder `<name>_3D` with the
`.e3d` installation spaces of the archive, and `<name>_import_report.txt`,
which says what was translated and what was not drawn.

Limits: only EPLAN's own archives are read, not native EPLAN project files that
are not archives. Pictures on pages are taken only from inside the archive.
Connections to functions that are on no exported page cannot be drawn. Without
Python (or in a build without scripting) the dialog still imports an `.epdz`,
but each **page comes in as a picture**, without editable symbols or wires.

---

## 3. The consent notice

EPLAN, sPlan and WSCAD imports open with a dialog titled
*Warning — Importing an EPLAN project (.zw1, .epdz)*,
*Warning — Importing an sPlan schematic (.spl8)* or
*Warning — Importing a WSCAD project*.

![The consent notice before an import](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/importing_projects-consent.png)

QElectroTech cannot tell where the file comes from or under what terms it was
given to you, so you confirm that:

- it is your own project, or one you have the right to use, and you may read
  and convert it;
- you will not publish or redistribute elements built from third-party symbols
  unless their source allows it;
- the import is at your own risk;
- neither QElectroTech, its maintainers nor its contributors can be held
  liable for unauthorised use of the data.

The **Import** button stays disabled until you tick **I have read and accept
these terms and conditions.** The notice appears **every time**, like the
`.edz` part import's. **FluidSIM does not show it**, because that importer never
takes over FluidSIM's symbols: it draws its own, and reads only connector
positions and data. QElectroTech does not provide or host any manufacturer or
third-party data; you are responsible for the terms of use of what you import.

---

## 4. Where the symbols go

The elements built from the source's symbols are **embedded in the project
only**, in the project's own collection. During the run they are written to a
temporary folder next to the target; QElectroTech embeds them and the folder is
removed. A folder left over by a run that was killed (for example by Cancel) is
cleaned up automatically on the next import if it is older than 24 hours.

Your user collection stays untouched unless you ask: tick **Keep the elements
made … in the user collection** (EPLAN, sPlan, WSCAD; off by default and
remembered) and they are written there too — EPLAN below `EPLAN_import/EPDZ` (an `.epdz`) or `EPLAN_import/ZW1` (a `.zw1`),
sPlan below `Imported/`, WSCAD below `Imported/WSCAD/`. The box carries the
reminder that such elements must not be published or redistributed unless the
source allows it. FluidSIM always embeds its own drawn symbols in the project.

---

## 5. Command line

Each program can also be run directly, for batch work (see the `README.md` in
each tool's folder under `tools/`):

```
python3 tools/eplan_import/eplan_zw1/epdz_nach_qet.py export.epdz target.qet
python3 tools/eplan_import/eplan_zw1/zw1_nach_qet.py project.zw1 target.qet
python3 tools/fluidsim_import/fluidsim_import.py CIRCUIT.circ [MORE.circ ...] OUTPUT.qet --qet /path/to/qelectrotech
python3 tools/splan_import/splan_to_qet.py schematic.spl8 target.qet
python3 tools/wscad_import/wscad_to_qet.py ProjectFolder target.qet
```

The `.epdz` program writes its parts into the user collection unless you add
`--no-collection` (the dialog adds it for you unless the box is ticked). The
`.zw1` program works the other way round: it writes them there only if you add
`--collection` (the dialog adds it when the box is ticked). From a
shell, set `QET_BINARY` (and, for sPlan and WSCAD,
`QET_COMMON_ELEMENTS_DIR` and `QET_CUSTOM_ELEMENTS_DIR`) so the program finds
the QElectroTech to run.

---

See also: **[Importing EPLAN parts](edz_import)** ·
**[Linking elements](element_linking)** ·
**[Folio links](folio_links)** ·
**[The project database](project_database)**

Single parts from manufacturers (not whole projects) are on the
**[Part import](part_import)** page. A PDF that QElectroTech printed or
exported can be turned back into a project with the command-line
**[PDF import](pdf_import)**.

> Checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand, the **File** menu entry (it reads *Import EPLAN project (.zw1, .epdz)…*), its consent notice (title *Warning — Importing an EPLAN project (.zw1, .epdz)*), the *Import an EPLAN project* dialog and its file chooser with the four filters. Not run: an import of a real `.zw1` or `.epdz`; no `.zw1` sample was at hand, so §2.1 (what a `.zw1` becomes, how it is unpacked, its limits) is taken from the PR descriptions (#2149, #2177), `tools/eplan_import/README.md` and the dialog and `eplanprojectimport.cpp` source, not from a run on a real archive.
> Earlier: checked against upstream master `98d04e2a9` on 2026-12-14 (the See also lines only).
> Earlier: checked against build `7d5728e20` on 2026-12-05 (the See also line only). The rest of the page: checked against build `3a06a1c6d` on 2026-12-01 (by hand): the menu, the consent
> notice and the WSCAD dialog were opened, and a small self-made EPLAN project and
> WSCAD project were converted with the command-line programs. The FluidSIM and
> sPlan sections are taken from the program source and its documentation.

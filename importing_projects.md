# Importing projects from other CAD programs

QElectroTech can open a project made in another electrical CAD program and
turn it into an ordinary, editable QElectroTech project (`.qet`). Four
importers exist, all in the **File** menu:

![The File menu with the four import entries](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/importing_projects-file-menu.png)

| Menu entry | Source | What you choose |
|---|---|---|
| **Import EPLAN project (.epdz)…** | EPLAN export archive (the package EPLAN writes for eVIEW / eBUILD) | one `.epdz` file |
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
| QElectroTech built with scripting | yes, otherwise pages come in as pictures | **yes**; without it the menu entry is not there | yes | yes |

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

| | EPLAN `.epdz` | FluidSIM `.circ` | sPlan `.spl8` | WSCAD folder |
|---|---|---|---|---|
| Folios | one per EPLAN page, with title, page number, plant `=` and location `+` | one per circuit; a LOGO program gets its own folio | one per sheet; sheets without a circuit become documentation folios | one per schematic page (`.wsELD`), with frame, title block and free graphics |
| Symbols | every EPLAN symbol with its own graphics and terminals | every part drawn anew after ISO 1219-1 / IEC 60617 | standard symbols of the common collection; other devices become labelled boxes | every symbol with a device tag, with WSCAD's own graphics and texts |
| Wires | where EPLAN drew them, following the EPLAN corners; colour, section, potential | one per wire; T distributors become one net | derived from the drawing, **laid out anew** on the grid | the connection list; colour, section, potential |
| Folio reports | interruption points, paired | no | rails of the same name on different sheets; unnamed arrows | interruption arrows with a target |
| Master/slave | coils / protective devices with their contacts | valve solenoid with valve, relay coil with contacts, also across folios | coil with contacts (by sPlan parent id, else same designator) | coil / master with the contacts of the same designator |
| Part data | article, order number, designation, function text | label and the values shown at the part (`p = 6 bar`, `24 V`) | none (sPlan knows no articles; optional mapping file) | article and manufacturer |
| Written beside the project | `_devices.csv`, `_connections.csv`, `_3D/`, `_import_report.txt` | nothing | `_open_questions.txt` | `_devices.csv`, `_connections.csv`, `_open_questions.txt` |
| Consent notice | yes | no | yes | yes |

### 2.1 EPLAN project (`.epdz`)

**File > Import EPLAN project (.epdz)…** reads the archive EPLAN writes for
EPLAN eVIEW / eBUILD (a 7-Zip package; QElectroTech unpacks it itself, no
7-Zip install needed). The dialog is titled *Import an EPLAN project*. Fields:
**EPLAN export archive (.epdz):**, **Save as:**, **Also write a PDF (takes a
while on big projects)**, **Keep the parts made from the EPLAN symbols in the
user collection**, **Import program:**, **Python:**.

What comes across:

- one folio per EPLAN page, in archive order;
- every symbol as an element with its own drawn graphics and terminals named
  after EPLAN's connection point designations;
- article, order number, designation and function text as element information;
- conductors between those terminals where EPLAN drew a connection, following
  the corners of the EPLAN line, with colour, cross-section and potential;
- interruption points as linked **report** arrows (next / previous report);
- coils and protective devices as **masters** linked to their contacts
  (**slaves**);
- the page frame, title block, structure and location boxes and the other
  drawing as folio graphics. EPLAN's frame has its own column and row
  numbering, so QElectroTech's column and row headers are switched off on every
  folio, and each report arrow's own label is left empty because EPLAN's page
  text beside the arrow already names its target.

Written beside the project (anew on every import):
`<name>_devices.csv`, `<name>_connections.csv`, the folder `<name>_3D` with the
`.e3d` installation spaces of the archive, and `<name>_import_report.txt`,
which says what was translated and what was not drawn.

Limits: only archives from EPLAN's export are read, not native EPLAN project
files. Pictures on pages are taken only from inside the archive. Without Python
(or in a build without scripting) the dialog still imports the archive, but
each **page comes in as a picture**, without editable symbols or wires.

### 2.2 FluidSIM 6 circuit (`.circ`)

**File > Import FluidSIM circuit (.circ)…** opens a file dialog where you may
select several `.circ` files (a `.circ` is gzip-packed XML); each becomes a
folio of one project. Then you choose **Save the imported project as** and a
progress window *Importing n FluidSIM circuit(s) …* runs. There is no options
dialog.

What comes across:

- every part with connectors (pneumatic, hydraulic, electric, digital) as an
  element with **its own graphics** after ISO 1219-1 / IEC 60617 — only
  connector positions and data are read from the file, never FluidSIM's
  artwork — with the part's rotation, mirroring and scale; terminals keep their
  port numbers (1, 2, 3, 12, 14 …);
- the label (-QM1, -MB1 …); valves, cylinders and manual switches without one
  get the next free label after IEC 81346-2. Values FluidSIM shows at the part
  become element texts and go into the comment;
- wires as conductors between the same terminals; T distributors become one
  net; silencers and blind plugs are drawn at the port they close;
- valve solenoid with valve, and relay coil with contacts, as master/slave
  links, also across folios;
- **GRAFCET** charts: steps, transitions, actions, branches, synchronisations
  and jumps;
- each folio gets the smallest paper it fits (A4 to A0).

Limits: frame and title block, tables, state diagrams, parts lists and
distance rules are not imported, nor simulation values. FluidSIM stores no
manufacturer or order number, so there is no part data. FluidSIM does not need
to be installed; if it is, part names can additionally be taken in another
language from its translation file (command line only).

### 2.3 sPlan 8 schematic (`.spl8`)

**File > Import sPlan schematic (.spl8)…**. The dialog (*Import an sPlan
schematic*) has **sPlan schematic (.spl8):**, **Save as:**, **Also write a PDF
and a comparison with …** (a PDF with the original page and the new sheet side
by side), **Keep the elements made by the import in the user collection**,
**Import program:** and **Python:**.

sPlan stores no nets, so the connections are **derived from the drawing**
(wire ends on parts, junction dots, arrow texts). The project is then drawn
**anew, not copied**: devices in rows in the original order, on the grid,
straight wires with a track of their own between rows, potentials such as
24 VDC or L1 as a rail on top and GND, 0 V or PE as a rail at the bottom. Rails
with the same name on different sheets become folio reports. Cross references
are written as `/folio/column`. A row that does not fit goes on a continuation
sheet; texts with no part go at the bottom of the sheet; photos and data
sheets become documentation folios. At the end QElectroTech's layout check
runs and its fixes are applied.

Symbols: contacts (slave), contactor coils (master), terminals, circuit
breakers, RCDs, AC/DC motors and NTCs become standard symbols of the common
collection; everything else (power supplies, PLC modules, drives, devices
shown as a picture) becomes a **labelled device box** with the terminals of the
sPlan part.

Beside the project: `<name>_open_questions.txt` lists what the schematic does
not say clearly (an unnamed arrow, a device that is only a photo, a terminal
without a name). With the PDF option, `<name>_comparison.pdf`; pictures go to
`<name>_images/`.

Limits: sPlan 7 and older are not read. Parts are recognised by sPlan's
(German) library names; unusual schematics may trip the reader. sPlan knows no
articles, so there is no part data unless you supply an optional mapping file
(`<target>_mapping.json`, command line only).

### 2.4 WSCAD project (folder)

**File > Import WSCAD project…**. The dialog (*Import a WSCAD project*) asks
for **WSCAD project folder:** — the folder that contains `Database/WSCAD6.db`
and the `.wsELD` page files — plus **Save as:**, **Also write a PDF**, **Keep
the elements made from the WSCAD symbols in the user collection**, **Import
program:** and **Python:**. It is the same dialog as sPlan's. The Python
program needs the `cryptography` module because WSCAD packs its page files with
AES; the key is stored inside each file, so no WSCAD licence or installation is
involved.

![The WSCAD import dialog](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/importing_projects-wscad-dialog.png)

The sPlan dialog is the same with sPlan's own labels. After the consent
notice a file (or, for WSCAD, folder) chooser opens at once; if you cancel it
the dialog stays open and you can also drop the source onto it.

What comes across: every schematic page as a folio with its frame and title
block (real millimetres) and the title-block values (page title, sheet, plant
`=`, location `+`); every symbol with a device tag as an element with WSCAD's
own graphics, texts and terminals in WSCAD's direction; article and
manufacturer as element information; the **connection list** of the database as
conductors with colour, cross-section and potential; interruption arrows with a
target as linked reports; coils/masters and contacts of the same designator as
master/slave. WSCAD's own cross-reference texts are kept and QElectroTech's are
switched off.

Beside the project: `<name>_devices.csv`, `<name>_connections.csv` and
`<name>_open_questions.txt` (what was not drawn, and why).

Limits: fluid, cabinet, terminal, cable, PLC and report pages are not
imported; `.wsPRAX` backups are not read, only project folders. Conductors
follow QElectroTech's routing, not the route drawn in WSCAD. PE wires come in
solid, not dashed. PLC cards and channels become plain elements, not linked as
PLC master and channels. Wire numbers (wire attributes) are not taken over as
conductor numbers.

---

## 3. The consent notice

EPLAN, sPlan and WSCAD imports open with a dialog titled
*Warning — Importing an EPLAN project (.epdz)*,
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
remembered) and they are written there too — EPLAN below `EPLAN_import/EPDZ`,
sPlan below `Imported/`, WSCAD below `Imported/WSCAD/`. The box carries the
reminder that such elements must not be published or redistributed unless the
source allows it. FluidSIM always embeds its own drawn symbols in the project.

---

## 5. Command line

Each program can also be run directly, for batch work (see the `README.md` in
each tool's folder under `tools/`):

```
python3 tools/eplan_import/eplan_zw1/epdz_nach_qet.py export.epdz target.qet
python3 tools/fluidsim_import/fluidsim_import.py CIRCUIT.circ [MORE.circ ...] OUTPUT.qet --qet /path/to/qelectrotech
python3 tools/splan_import/splan_to_qet.py schematic.spl8 target.qet
python3 tools/wscad_import/wscad_to_qet.py ProjectFolder target.qet
```

The EPLAN program writes its parts into the user collection unless you add
`--no-collection` (the dialog adds it for you unless the box is ticked). From a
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

> Checked against upstream master `98d04e2a9` on 2026-12-14 (the See also lines only).
> Earlier: checked against build `7d5728e20` on 2026-12-05 (the See also line only). The rest of the page: checked against build `3a06a1c6d` on 2026-12-01 (by hand): the menu, the consent
> notice and the WSCAD dialog were opened, and a small self-made EPLAN project and
> WSCAD project were converted with the command-line programs. The FluidSIM and
> sPlan sections are taken from the program source and its documentation.

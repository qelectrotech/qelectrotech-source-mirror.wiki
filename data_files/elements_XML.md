# The `.elmt` symbol file format

This page and the pages under it describe the XML in a QElectroTech symbol
file (`.elmt`): what each tag and attribute means, which values QElectroTech
writes, and what it accepts when it reads a file. They are written for people
who build tools around the format (generators, converters, database
import/export, library synchronisers) and for anyone who wants to write a
symbol without the symbol editor.

QElectroTech's source code is the authority, and every page names the function
that writes the part it describes. Checked against QElectroTech master of
2026-12-20. To check files by machine, use the XML schema below.

## A minimal symbol

```xml
<definition type="element" version="0.100.0" link_type="simple"
            width="40" height="20" hotspot_x="20" hotspot_y="10">
    <uuid uuid="{9e0b5c1e-3f4a-4d6b-9a77-2f1f2b0f0c11}"/>
    <names>
        <name lang="en">Resistor</name>
        <name lang="fr">Résistance</name>
    </names>
    <elementInformations>
        <elementInformation name="manufacturer" show="1">ACME</elementInformation>
    </elementInformations>
    <informations>Author: me. License: CC-BY 3.0</informations>
    <description>
        <rect x="-10" y="-4" width="20" height="8" rx="0" ry="0"
              style="line-style:normal;line-weight:normal;filling:none;color:black"
              antialias="false"/>
        <line x1="-20" y1="0" x2="-10" y2="0" end1="none" end2="none"
              length1="1.5" length2="1.5"
              style="line-style:normal;line-weight:normal;filling:none;color:black"
              antialias="false"/>
        <line x1="10" y1="0" x2="20" y2="0" end1="none" end2="none"
              length1="1.5" length2="1.5"
              style="line-style:normal;line-weight:normal;filling:none;color:black"
              antialias="false"/>
        <terminal x="-20" y="0" orientation="w" name="1" type="Generic"
                  uuid="{4b6c7e8a-1111-4c2d-8e9f-0a1b2c3d4e5f}"/>
        <terminal x="20" y="0" orientation="e" name="2" type="Generic"
                  uuid="{4b6c7e8a-2222-4c2d-8e9f-0a1b2c3d4e5f}"/>
    </description>
</definition>
```

Coordinates are in pixels, relative to the hotspot: `(0, 0)` is the point the
mouse holds when the symbol is placed. One grid step of the folio is 10 pixels.

## definition — the root

`<definition type="element" …>`. A file whose root is not `definition`, or
whose `type` is not `element`, is not a symbol. Attributes:
**[definition attributes](elements_definition_attribute)**.

Children, in the order the symbol editor writes them
(`ElementScene::toXml()`, `sources/editor/elementscene.cpp`):

| Child | Written | Page |
|---|---|---|
| `uuid` | always | [uuid](elements_child_uuid) |
| `names` | always | [names](elements_child_names) |
| `kindInformations` | `master`, `slave`, `terminal`, or when the symbol has other kind information (junction roles, a hand-set frame) | [kindInformations](elements_child_kindInformations) |
| `elementInformations` | `simple`, `master`, `slave`, `terminal`, `junction`, `thumbnail` | [elementInformations](elements_child_elementInformations) |
| `customInformations` | when the symbol defines custom properties | [customInformations](elements_child_customInformations) |
| `informations` | when not empty | [informations](elements_child_informations) |
| `layoutReference` | when the symbol has a cabinet layout picture | [below](#layoutreference-the-cabinet-layout-picture) |
| `description` | always | [description](elements_child_description) |

QElectroTech looks children up by tag name, so a reader should not depend on
the order.

## `layoutReference`: the cabinet layout picture

A picture of the device for the [cabinet layout](cabinet_layout), chosen in the
[symbol editor](element_editor). The file is the text of the tag.

| Attribute | Values | Meaning |
|---|---|---|
| `source` | `direct`, `reference` | an embedded file, or another symbol of the collection |
| `reference` | a collection path | the other symbol; only with `source="reference"` |
| `format` | `svg`, `png`, `jpg` | the kind of the embedded file; absent when nothing is embedded |
| `encoding` | `base64` | the text is base64. Absent for an SVG written as is, in a CDATA section |

```xml
<layoutReference source="direct" format="svg"><![CDATA[<svg ...>...</svg>]]></layoutReference>
```

Added in PR [#2257](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2257).

## Checking a file: XML schema and checker

[`tools/elmt_schema/`](https://github.com/qelectrotech/qelectrotech-source-mirror/tree/master/tools/elmt_schema)
holds:

| File | What it is |
|---|---|
| [`elmt.xsd`](https://github.com/qelectrotech/qelectrotech-source-mirror/blob/master/tools/elmt_schema/elmt.xsd) | An XML Schema (XSD 1.0) for `.elmt` files. Works with any validator. |
| [`check_elmt.py`](https://github.com/qelectrotech/qelectrotech-source-mirror/blob/master/tools/elmt_schema/check_elmt.py) | Runs the schema, then the checks XSD 1.0 cannot express. Python 3 only. |
| [`README.md`](https://github.com/qelectrotech/qelectrotech-source-mirror/blob/master/tools/elmt_schema/README.md) | Every check, and the results on the official collection. |

```bash
xmllint --noout --schema elmt.xsd my_symbol.elmt
python3 check_elmt.py my_symbol.elmt              # one file
python3 check_elmt.py --warnings my_collection/   # a folder, warnings too
```

`check_elmt.py` exits with 0 when no file has an error and 1 when one has, so
a generator can run it on its own output. It uses `lxml` when it is
installed, otherwise the system `libxml2`.

What the schema accepts and refuses:

- Everything the symbol editor writes today, and the old forms QElectroTech
  still reads (`orientation` on `definition`, `<input>`, `size` on `<text>`, …).
- **It is stricter than QElectroTech on purpose:** uuids are required on the
  symbol and on every terminal, and an unknown tag or attribute is an error,
  because QElectroTech would drop it without a word.

The checker adds what a schema cannot say: `kindInformation` values that
depend on `link_type`, polygon points numbered without a gap, two terminals
with one uuid, embedded pictures that really are PNG, JPEG or SVG, and
information keys that look misspelt or use an old name (`provider` for
`supplier`).

All 9 028 symbols of the official collection pass, except seven with real
mistakes, fixed in
[qelectrotech-elements#105](https://github.com/qelectrotech/qelectrotech-elements/pull/105).

`misc/definition_element.dtd` in the source tree is far older than today's
format; no current symbol passes it.

## Reading and writing the format safely

- **Unknown is not an error.** A `kindInformation` QElectroTech does not know
  is kept and written back. An `elementInformation` key it does not know is
  treated as a custom property. An unknown tag inside `description` is
  skipped. Old files keep opening: there is no version check that refuses a
  file.
- **`version`** is the version of QElectroTech that last saved the file
  (`0.100.0`, `0.80`, …). It is information, not a format version.
- **The `<uuid>` changes on every save.** The symbol editor writes a new
  random uuid each time it saves. A tool that compares or synchronises
  symbols must not treat a changed uuid as "the drawing changed" — compare
  the content. A tool that *changes* a symbol must give it a new uuid: a
  project that already holds a symbol with the same uuid keeps its own copy
  (see [uuid](elements_child_uuid)).
- **The uuids of parts are stable.** Terminals and dynamic texts keep their
  `uuid`, and projects refer to terminals by it. Keep them when you rewrite a
  file; give a new part a new uuid.
- **Keys and enumerated values are case-sensitive**, and flags are compared
  against the exact string `true`.
- **Numbers** use `.` as the decimal separator; the editor rounds most
  coordinates to two decimals.
- The encoding is UTF-8.

## Files around the symbol

A collection is a folder tree. Each folder holds a `qet_directory` file that
gives the folder its translated names, in the same shape as a symbol's
`names`:

```xml
<qet-directory>
    <names>
        <name lang="en">Electric</name>
        <name lang="fr">Électrique</name>
    </names>
</qet-directory>
```

A project (`.qet`) carries its own copy of every symbol it uses, inside its
`<collection>`, as the same `<definition>` XML. A placed symbol stores its
`elementInformations` values in the project, not in the `.elmt`: the values in
the `.elmt` are the defaults a new copy starts with. See
**[Project XML](project_XML)**.

The official collection is
[qelectrotech-elements](https://github.com/qelectrotech/qelectrotech-elements):
9 028 `.elmt` files, a good set of real-world examples.

## `.elmt` and `.selmt`

QElectroTech reads and writes `.elmt` only; no released or development version
reads any other symbol format. Build new tools on `.elmt`.

## Where it lives in the source

| Part of the format | Source |
|---|---|
| Root, child order, size and hotspot | `ElementScene::toXml()`, `sources/editor/elementscene.cpp` |
| Link type, kind information, custom properties | `sources/properties/elementdata.cpp` |
| Information keys and their names | `QETInformation::elementInfoKeys()`, `sources/qetinformation.cpp` / `.h` |
| Information storage, key rule | `DiagramContext`, `sources/diagramcontext.cpp` |
| Graphic parts | `sources/editor/graphicspart/part*.cpp` |
| Terminals | `TerminalData::toXml()`, `sources/properties/terminaldata.cpp` |
| Names | `NamesList`, `sources/NameList/nameslist.cpp` |

See also: [Symbol editor](element_editor) · [Linking elements: master, slave and terminal](element_linking) · [Symbols and parts](symbols_and_parts)

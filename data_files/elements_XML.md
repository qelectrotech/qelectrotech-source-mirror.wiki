# The `.elmt` symbol file format

This page and the pages under it describe the XML in a QElectroTech symbol
file (`.elmt`): what each tag and attribute means, which values QElectroTech
writes, and what it accepts when it reads a file. They are written for people
who build tools around the format (generators, converters, database
import/export, library synchronisers) and for anyone who wants to write a
symbol without the symbol editor.

There is no XSD schema. QElectroTech's source code is the authority, and every
page names the function that writes the part it describes. Checked against
QElectroTech master of 2026-12-20.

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
| `description` | always | [description](elements_child_description) |

QElectroTech looks children up by tag name, so a reader should not depend on
the order.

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

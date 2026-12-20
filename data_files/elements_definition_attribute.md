# Attributes of `definition`

parent : [The `.elmt` symbol file format](elements_XML)

```xml
<definition type="element" version="0.100.0" link_type="simple"
            width="40" height="20" hotspot_x="20" hotspot_y="10">
```

Written by `ElementScene::toXml()` in `sources/editor/elementscene.cpp`; read by
`ElementData::fromXml()` (`sources/properties/elementdata.cpp`) and
`Element::buildFromXml()` (`sources/qetgraphicsitem/element.cpp`).

| Attribute | Value | Required |
|---|---|---|
| `type` | always `element` | yes — any other value and the file is not a symbol |
| `width`, `height` | integers, pixels | yes |
| `hotspot_x`, `hotspot_y` | integers, pixels | yes |
| `version` | the QElectroTech version that saved the file | no |
| `link_type` | see below; default `simple` | no |
| `default_layer` | name of a layer | no |
| `orientation` | legacy, ignored | no — never written any more |

**`width`, `height`, `hotspot_x` and `hotspot_y` must be integers.** A symbol
where any of the four is missing or not an integer (`20.5`) is refused when
placed on a folio.

## Size and hotspot

`width` and `height` are the size of the box that holds the drawing. The
editor rounds them up to a multiple of 10 with a margin, so they are always a
multiple of 10 in a file it saved.

The hotspot is the point held by the mouse when the symbol is dragged, and the
centre of rotation. It is measured from the top-left corner of that box. Every
coordinate in [description](elements_child_description) is relative to the
hotspot, so the box runs from `(-hotspot_x, -hotspot_y)` to
`(width - hotspot_x, height - hotspot_y)`.

![The symbol box, its origin and the hotspot](https://qelectrotech.org/wiki_new/_media/doc/schema_xml_element1.png)

The editor computes all four from the drawing when it saves, unless the
symbol has a frame set by hand (the kind information `fixed_frame`, see
[kindInformations](elements_child_kindInformations)); then the frame gives
them.

## version

`QetVersion::toXmlAttribute()` writes the version of the program that saved
the file: `0.100.0`, `0.100.1`, or older forms such as `0.80` and `0.90`. It
says who wrote the file, not which format it is in.

## link_type

What kind of symbol this is. The English label is the one in the symbol
editor's **Type** list.

| Value | Label | What it is |
|---|---|---|
| `simple` | Simple | An ordinary symbol. The default when the attribute is missing. |
| `master` | Master | A coil, protection, changeover or PLC that slaves link to (cross-references). |
| `slave` | Slave | A contact that links to a master. |
| `next_report` | Next sheet reference | Folio report arrow to the next sheet. |
| `previous_report` | Previous sheet reference | Folio report arrow to the previous sheet. |
| `terminal` | Terminal block | A terminal of a terminal block; appears in the terminal strip editor. |
| `junction` | Junction | A junction; its connections can be given a source and targets. |
| `thumbnail` | Thumbnail | A device outline for cabinet and assembly drawings. In the official collection, the `98_graphics/99_assembly_plan` symbols and most manufacturer-article symbols. |
| `conductor_definition` | Conductor definition | A wire definition mark: a stroke across a wire showing its colour and section. |

An unknown value is read as `simple`. Masters, slaves and terminals carry
extra settings in [kindInformations](elements_child_kindInformations); see
[Linking elements: master, slave and terminal](element_linking) for what they
do.

## default_layer

The name of a layer every new copy of the symbol is put on when it is placed
on a folio. Written only when set. See [Layers](layers).

## orientation (legacy)

Not written since the change that removed it (git
[971ce1f](https://github.com/qelectrotech/qelectrotech-source-mirror/commit/971ce1facb08092c68cc9c72df1912e786bc8018)).
Old files may still carry it, usually as `orientation="dyyy"`; it is
ignored. Do not add it to new symbols.

It used to hold four characters, one each for north, east, south and west:
`d` the default direction, `y` allowed, `n` not allowed.

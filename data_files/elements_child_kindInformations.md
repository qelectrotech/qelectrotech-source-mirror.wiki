# kindInformations

Settings that belong to the kind of symbol. Written when the
[`link_type`](elements_definition_attribute#link_type) is `master`, `slave` or
`terminal`, and for any symbol that carries one of the
[other keys](#other-keys) below.

parent : [definition](elements_XML)

children : `kindInformation`, plus `slaveContactGroups` and `plcMasterData` for
masters.

For what these values *do*, see
**[Linking elements: master, slave and terminal](element_linking)**. This page
is the XML vocabulary only.

Source: `ElementData::kindInfoToXml()` / `ElementData::kindInfoFromXml()` in
`sources/properties/elementdata.cpp`.

## kindInformation

```xml
<kindInformation name="type">coil</kindInformation>
```

The `name` attribute selects the key; the element text is the value. An entry
without a `name` attribute is skipped. An unrecognised value falls back to the
first value listed below and logs a warning — it is never an error.

### link_type="master"

| `name` | Values | Default |
|---|---|---|
| `type` | `coil`, `protection`, `commutator`, `plc` | `coil` |
| `max_slaves` | integer | `-1` (unlimited) — **not written when `-1`** |

`max_slaves` counts **slave elements**, not contacts.

### link_type="slave"

| `name` | Values | Default |
|---|---|---|
| `type` | `simple`, `power`, `delayOn`, `delayOff`, `delayOnOff`, `plc` | `simple` |
| `state` | `NO`, `NC`, `SW`, `Other` | `NO` |
| `number` | integer | — |

All three are always written.

### link_type="terminal"

| `name` | Values | Default |
|---|---|---|
| `type` | `generic`, `fuse`, `sectional`, `diode`, `ground`, `antiparallel_diodes`, `resistor`, `varistor`, `test_socket`, `diode_reversed` | `generic` |
| `function` | `generic`, `phase`, `neutral` | `generic` |
| `form` | `feed_through_2`, `feed_through_3`, `feed_through_4`, `multi_level`, `sectionable`, `fuse`, `block`, `sensor_actuator`, `pluggable` | none — **not written when there is no form** |

`type` and `function` are always written.

## slaveContactGroups

Masters only, and written only when contact groups are enabled. Its presence on
load is what re-enables them.

```xml
<slaveContactGroups>
    <group type="NO" subtype="simple" contactCount="2" terminalCount="2">
        <label>13</label>
        <label>14</label>
    </group>
</slaveContactGroups>
```

| Attribute of `<group>` | Values | Default |
|---|---|---|
| `type` | `NO`, `NC`, `SW`, `Other` | `NO` |
| `subtype` | `simple`, `power`, `delayOn`, `delayOff`, `delayOnOff`, `plc` | `simple` |
| `contactCount` | integer | `1` |
| `terminalCount` | integer | `1` |

`<label>` children give the terminal names in order.

## plcMasterData

Masters with `type` = `plc` only. Carries `rowHeight`, then `<breakPositions>`
(`<break>` children; the older `breakAfter` attribute is still read),
`<columnWidths>`, `<columnVisibility>`, `<columnNames>`, `<columnOrder>`,
`<headerFont>`, `<cellFont>`, `<showHeaders>`, and `<plcIOs>` containing
`<plcIO>` entries with `type`, `address`, `functionText`, `comment`,
`crossRef`, `terminalCount` and `<terminal>` children.

## Other keys

Any `kindInformation` whose `name` is not one of the keys above is kept as it
is and written back on save, whatever the `link_type`. QElectroTech uses this
for settings that belong to the symbol rather than to one placed copy:

| `name` | Value | Effect |
|---|---|---|
| `corner` | `true` | The symbol only turns a wire. |
| `drawing_aid` | `true` | A drawing aid: steers the drawing (an interruption point stops automatic connections), drawn light grey, never printed or exported, no label. |
| `takes_conductor_color` | `true` | The symbol is drawn in the colour of the wires connected to it, when they all share one. |
| `fixed_frame` | `true` | The symbol's frame was set by hand: `width`, `height` and the hotspot come from it instead of being computed from the drawing. |
| `junction_source` | terminal uuid | Junctions: the connection the wire comes in at. |
| `junction_target_1` … `junction_target_3` | terminal uuid | Junctions: the connections it goes on to. |

As with the flags in elementInformations, `true` must be written exactly so.


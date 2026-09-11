# kindInformations

Written **only** when the [`link_type`](elements_definition_attribute#link-type)
of the element is `master`, `slave` or `terminal`. Absent for every other type.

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
| `type` | `generic`, `fuse`, `sectional`, `diode`, `ground` | `generic` |
| `function` | `generic`, `phase`, `neutral` | `generic` |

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

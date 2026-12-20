# plc_table

Where a PLC master symbol draws its table of inputs and outputs.

```xml
<plc_table x="-40" y="20" style="line-style:normal;line-weight:normal;filling:none;color:black" uuid="{…}" antialias="false"/>
```

parent : [description](elements_child_description)

| Attribute | Meaning |
|---|---|
| `x`, `y` | top-left corner of the table, rounded to 2 decimals |
| `style`, `antialias`, `uuid` | as for every shape, see [description](elements_child_description#style) |

Only the position is here. The table's rows, columns, fonts and break
positions come from `plcMasterData` in
[kindInformations](elements_child_kindInformations#plcmasterdata), so a
`plc_table` means something only in a symbol with `link_type="master"` and the
master `type` `plc`.

Written by `PartPlcTable::toXml()`, `sources/editor/graphicspart/partplctable.cpp`.

See also: [PLC modules](plc_modules)

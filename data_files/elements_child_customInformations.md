# customInformations

parent : [definition](elements_XML)

children : `customInformation`

The custom properties the symbol defines: keys of its own, beyond the ones
QElectroTech knows (see [elementInformations](elements_child_elementInformations)).
Declaring a key here makes every placed copy show it, empty, ready to be filled
in — without it, a custom property only exists once it has a value.

```xml
<customInformations>
    <customInformation name="address_a"/>
    <customInformation name="erp_id"/>
</customInformations>
```

| Attribute | Meaning |
|---|---|
| `name` | The key. It must match `^[a-z0-9-_]+$`; an entry that does not is dropped when read, and so is a repeated one. |

Written only when the symbol has at least one custom property. The values
themselves are not here: a value, when there is one, is an
`elementInformation` with the same key.

The symbol editor turns the name the user types into a key by lower-casing it,
dropping accents, turning spaces into `_` and leaving out anything else a key
cannot hold: *Address A* becomes `address_a` (`QETInformation::toInfoKey()`).

A version of QElectroTech that does not know `customInformations` ignores it.

Written by `ElementData::customInfoToXml()`, read by `ElementData::fromXml()`,
`sources/properties/elementdata.cpp`.

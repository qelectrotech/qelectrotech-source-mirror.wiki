# elementInformations

parent : [definition](elements_XML)

children : `elementInformation`

```xml
<elementInformations>
    <elementInformation show="1" name="comment">comments</elementInformation>
</elementInformations>
```

The `name` attribute selects the key, the element text is the value, and
`show` controls whether the value is displayed on the diagram.

The full list of accepted keys is `QETInformation::elementInfoKeys()` in
`sources/qetinformation.cpp`.

## Behaviour flags

Three keys change how QET treats the element rather than describing it. All
three are compared against the **exact string `"true"`** — `"True"`, `"1"` and
`"yes"` are read as *not set*.

| `name` | Applies to | Effect |
|---|---|---|
| `potential_isolating` | terminal elements | Potential does not propagate through the terminal; the two sides are numbered separately. |
| `auto_num_locked` | terminal elements | Terminal renumbering skips this terminal. |
| `exclude_from_bom` | any element | Element is omitted from the nomenclature / BOM. |

## Auxiliary blocks

Four auxiliary blocks, `auxiliary1` … `auxiliary4`, each with `description_`,
`designation_`, `manufacturer_`, `manufacturer_reference_`,
`machine_manufacturer_reference_`, `supplier_`, `quantity_` and `unity_`
variants — for example `manufacturer_reference_auxiliary2`. They let the
nomenclature list accessories sold with a component as separate line items.

See also: **[Linking elements: master, slave and terminal](element_linking)**

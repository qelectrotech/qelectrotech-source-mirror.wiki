# elementInformations

parent : [definition](elements_XML)

children : `elementInformation`

Data about the device the symbol stands for: label, manufacturer, order
number and so on. The values written in the `.elmt` are the **defaults** each
new copy starts with when it is placed; once placed, a copy's values live in
the project and are edited there.

Written for `link_type` `simple`, `master`, `slave`, `terminal`, `junction`
and `thumbnail`. Not written for folio reports and conductor definitions.

```xml
<elementInformations>
    <elementInformation name="label" show="1">-K1</elementInformation>
    <elementInformation name="manufacturer" show="1">ACME</elementInformation>
    <elementInformation name="manufacturer_reference" show="1">AC-1234</elementInformation>
</elementInformations>
```

| Attribute | Meaning |
|---|---|
| `name` | The key, see the table below. |
| `show` | `1` when the value is meant to be displayed, `0` otherwise. |

The value is the text content. Written by `DiagramContext::toXml()`
(`sources/diagramcontext.cpp`):

- **an empty value is not written** — a key absent from the file and a key
  with an empty value mean the same;
- leading and trailing spaces are trimmed;
- a key must match `^[a-z0-9-_]+$` (lower case, digits, `-`, `_`). An entry
  whose key does not match is dropped when the file is read.

## Keys

The keys QElectroTech knows, in the order of `QETInformation::elementInfoKeys()`
(`sources/qetinformation.cpp`). The English name is the one the interface
shows (`QETInformation::translatedInfoKey()`).

| Key | Name in the interface | Notes |
|---|---|---|
| `formula` | Label formula | Pattern the label is computed from, e.g. `-%prefix%autonum`. |
| `label` | Label | The device tag, `-K1`. |
| `terminal_number` | Terminal number | Terminal blocks. |
| `plant` | Plant (=) | IEC 81346 function aspect. |
| `location` | Location (+) | IEC 81346 location aspect. |
| `higher_plant` | Higher-level function (==) | |
| `higher_location` | Higher-level location (++) | |
| `comment` | Annotation | |
| `function` | Function | |
| `description` | Textual description | |
| `designation` | Article number | |
| `manufacturer` | Manufacturer | |
| `manufacturer_reference` | Order number | |
| `model` | Model | |
| `device_type` | Device type | |
| `category` | Category | |
| `voltage_rating` | Rated voltage | |
| `current_rating` | Rated current | |
| `notes` | Notes | |
| `machine_manufacturer_reference` | Internal number | |
| `supplier` | Supplier | |
| `quantity` | Quantity | |
| `unity` | Unity | The unit the quantity is counted in. |
| `width` | Width [mm] | |
| `height` | Height [mm] | |
| `depth` | Depth [mm] | |
| `unit_price` | Unit price | |
| `labour_time` | Labour time [h] | |
| `auxiliary1` … `auxiliary4` | Auxiliary block 1 … 4 | See below. |
| `plc_type` | Type PLC | |
| `plc_address` | PLC address | |
| `plc_function` | PLC function | |
| `plc_comment` | PLC comment | |
| `plc_crossref` | PLC cross-reference | |
| `xref` | Cross-reference | |
| `exclude_from_bom` | Exclude from the bill of materials | Flag, see below. |

### Auxiliary blocks

Each of the four auxiliary blocks has the key `auxiliaryN` and eight more
keys with the suffix `_auxiliaryN`:

`description_auxiliaryN`, `designation_auxiliaryN`, `manufacturer_auxiliaryN`,
`manufacturer_reference_auxiliaryN`, `machine_manufacturer_reference_auxiliaryN`,
`supplier_auxiliaryN`, `quantity_auxiliaryN`, `unity_auxiliaryN`

— for example `manufacturer_reference_auxiliary2`. They let the bill of
materials list accessories sold with a component as separate lines.

### Keys the program keeps for itself

Not in the list above, but read and written:

| Key | Meaning |
|---|---|
| `formula_id` | Uuid of the project's numbering rule the `formula` follows. Only with a non-empty `formula`. |
| `outside_box` | `true`: the symbol sits inside a structure box but does not belong to it (IEC 61082-1, 7.1.6.5). Written only when set. |
| `label_shown` | Whether the label is shown. |
| `potential_isolating` | Flag, see below. |
| `auto_num_locked` | Flag, see below. |

### Behaviour flags

Compared against the **exact string `true`** — `True`, `1` and `yes` read as
*not set*.

| Key | Applies to | Effect |
|---|---|---|
| `potential_isolating` | terminal blocks | Potential does not pass through the terminal; the two sides are numbered separately. |
| `auto_num_locked` | terminal blocks | Terminal renumbering skips this terminal. |
| `exclude_from_bom` | any symbol | Left out of the bill of materials. |

### Any other key: custom properties

A key that is in none of the lists above is a **custom property**: QElectroTech
shows it, lets the user edit it, and writes it back unchanged. A tool can
therefore add its own data under its own keys (for example `erp_id`), as long
as each key matches `^[a-z0-9-_]+$`. To make the symbol editor offer a custom
property even while it is empty, declare it in
[customInformations](elements_child_customInformations).

See also: **[Linking elements: master, slave and terminal](element_linking)** · [Variables](variables)

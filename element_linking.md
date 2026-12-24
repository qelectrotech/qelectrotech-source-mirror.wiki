# Linking elements: master, slave and terminal

Most elements in the collection are **simple**: they are drawn, placed, wired,
and that is all. A handful of element types do more — they link to each other,
they constrain what the user can connect, and they change what appears in the
cross-reference block and in the bill of materials.

That behaviour is decided by **one attribute in the `.elmt` file**, and set in
the element editor under *File → Element properties*. This page documents what
each choice does, what it writes to the file, and which options are safe to
rely on today.

> The authoritative source for everything below is
> `sources/properties/elementdata.cpp` (`typeFromString`, `masterTypeToString`,
> `slaveTypeToString`, `slaveStateToString`, `kindInfoToXml`, `kindInfoFromXml`)
> and `sources/editor/ui/elementpropertieseditorwidget.cpp` for the editor side.

---

## 1. The base type — `link_type`

`link_type` is an attribute of the root `<definition>` tag:

```xml
<definition version="0.90" type="element" link_type="master"
            width="200" height="70" hotspot_x="100" hotspot_y="35">
```

| `link_type` | Editor label | What it means |
|---|---|---|
| `simple` | Simple | Ordinary element. **The default** — an unknown or missing value falls back to this. |
| `master` | Master | Owns a cross-reference: coils, protections, switches, PLC modules. |
| `slave` | Slave | A contact that attaches to a master and is listed in its cross-reference. |
| `next_report` | Next sheet reference | Sheet report, forward. |
| `previous_report` | Previous sheet reference | Sheet report, backward. |
| `terminal` | Terminal block | A terminal-strip terminal. |
| `thumbnail` | Thumbnail | Thumbnail element. |
| `conductor_definition` | Conductor definition | Conductor definition. |

Anything QET does not recognise silently becomes `simple` (with a warning on
stderr). There is no validation error, so a typo in a hand-edited `.elmt` file
shows up only as an element that mysteriously stopped cross-referencing.

`master`, `slave` and `terminal` are the three types that also write a
`<kindInformations>` block. The other types do not.

---

## 2. Master elements

```xml
<kindInformations>
    <kindInformation name="type">coil</kindInformation>
</kindInformations>
```

| `type` value | Editor label (FR) | Typical element |
|---|---|---|
| `coil` | Bobine | Contactor and relay coils. **The fallback value.** |
| `protection` | Organe de protection | Circuit breakers, thermal relays, fuses with contacts. |
| `commutator` | Commutateur / bouton | Selector switches, pushbuttons. |
| `plc` | Module PLC | PLC / I-O module (see §5). |

### `max_slaves` — how many slaves may attach

```xml
<kindInformations>
    <kindInformation name="type">coil</kindInformation>
    <kindInformation name="max_slaves">4</kindInformation>
</kindInformations>
```

Written **only when a limit is set**. The default is `-1`, meaning unlimited,
and `-1` is never written to the file — an absent `max_slaves` and
`max_slaves = -1` mean the same thing.

**`max_slaves` counts slave elements, not contacts.** One slave element can
itself declare `number = 4`, so a master with `max_slaves = 4` can end up
carrying far more than four physical contacts. This is the single most common
misreading of the feature; the master reports itself as full when the *count of
attached slave elements* reaches the limit, regardless of how many contacts
each of those slaves represents.

In the editor the limit is a checkbox plus a spin box, shown for `coil`,
`protection` and `commutator`. Selecting `plc` hides it and forces `-1`.

### Slave contact groups — declaring the real contact budget

A master can describe the contacts it actually offers, typed and labelled:

```xml
<kindInformations>
    <kindInformation name="type">coil</kindInformation>
    <slaveContactGroups>
        <group type="NO" subtype="simple" contactCount="2" terminalCount="4">
            <label>13</label>
            <label>14</label>
            <label>23</label>
            <label>24</label>
        </group>
        <group type="NC" subtype="simple" contactCount="1" terminalCount="2">
            <label>21</label>
            <label>22</label>
        </group>
    </slaveContactGroups>
</kindInformations>
```

| Attribute | Values | Meaning |
|---|---|---|
| `type` | `NO`, `NC`, `SW`, `Other` | Contact state. Defaults to `NO`. |
| `subtype` | `simple`, `power`, `delayOn`, `delayOff`, `delayOnOff`, `plc` | Contact kind. Defaults to `simple`. |
| `contactCount` | integer | How many contacts this group provides. Defaults to `1`. |
| `terminalCount` | integer | Terminals in the whole group, shared out over its contacts in order. Defaults to `1`. |
| `<label>` | text | One per terminal, in order (`13`, `14`, …). |

The whole block is written only when the *Contact groups* checkbox is ticked in
the editor; when it is present on load, that checkbox is ticked again. It is not
available for `plc` masters.

In the element editor, changing a group's contact count changes its terminal
count with it, keeping the same number of terminals per contact (2 by default,
3 for a changeover `SW`). A terminal count you type yourself stands until you
change the contact count again.

### Showing every declared contact in the comb

By default a master's contact comb (the cross-reference drawn as contacts under
a coil) shows only the slaves actually linked to it, in their order on the
sheets. When the master declares contact groups, it can show **all** of them
instead, before any slave is placed, so you can see which contacts are still
free.

Turn it on in the **Cross-references** tab (*Cross-references*) of a
project's properties, or of *Configure QElectroTech ▸ New project* for future projects
(see **[Preferences reference](preferences)** §2). Pick the element type, keep
**View contacts** selected, and tick **Show all slaves defined by the master**.
The checkbox is greyed out while *View cross* is
selected, and hidden for PLC masters, which always draw their I/O table.

With it on:

| Slot | Drawn as |
|---|---|
| Linked to a slave | as before: the slave's position, hover and double-click to jump to it |
| Free | the contact symbol and the terminal numbers from the group, with no position and no hover or double-click |
| A linked slave with no group assigned | added after the declared groups, in sheet order |

A master that declares no contact groups draws exactly as before, with or
without the option. It is saved in the project as the `showallconfiguredslaves`
attribute; a project without it has the option off.

**Status: shipped but unused.** Of the 6 918 elements in the `10_electric`
collection, **0** declare `slaveContactGroups` and **0** declare `max_slaves`.
The feature works, but no element in the shipped collection exercises it yet, so
a new element using it is breaking new ground rather than following a pattern.

### Draw no cross-references

> **Status: pending.** This section describes
> [PR #2266](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2266),
> not yet merged. Nothing here works until that lands: check the PR before
> trying it in your own build.

Some sheets carry their own references, for example in a table, and the drawn
ones are then there twice. In the **Cross-references** tab, beside *View
contacts* and *View cross*, choose **Draw nothing**. It is set for each kind of
device, as the other two are.

The links between a coil and its contacts stay, and so do the references at the
contacts. A coil with a contact display of its own still shows it. An older
version shows the contact symbols for such a project.

### Cross-references at the bottom of the sheet: stacking

In the same **Cross-references** tab, **Positioning :** chooses where a master's cross-reference is drawn: **Under the label of the element** or **Footer**.

At the bottom of the page, two coils in the same column used to draw their
cross-references on the same spot, so the texts printed over each other —
`1-B9` and `1-D9` read as one. Now, when the **texts** of two references
would overlap, the one belonging to the higher element is moved up, above
the other, in the same order as the elements on the sheet. References whose
texts do not overlap stay on the bottom row; frames, lines or empty margins
that merely touch do not count.

This is the checkbox **Stack references whose texts overlap**, one per element type
(coil, protective device, switch / button), in the project's properties and
in *Settings ▸ Configure QElectroTech ▸ New project*. It is **ticked by default**. Untick it and
references are placed exactly as before, overlapping or not. It is greyed out
with **Under the label of the element**, and not shown for PLC masters.

| | |
|---|---|
| In the file | `stackoverlapping="false"` on the project's `<xref>` element when unticked; a project without the attribute stacks |
| Re-placing | unticking or ticking the box re-places the open sheet at once; moving an element re-places the references too |
| Limitation | deleting a coil does not lower the references above it until the sheet is re-placed (moving an element, or reopening the project) |

Projects saved by older versions with an empty cross-reference position used to draw a contact's reference over its label. It now goes below the label, and the next save writes the position into the file ([#1263](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1263)).

---

## 3. Slave elements

```xml
<kindInformations>
    <kindInformation name="type" show="1">simple</kindInformation>
    <kindInformation name="state" show="1">NO</kindInformation>
    <kindInformation name="number" show="1">1</kindInformation>
</kindInformations>
```

All three keys are always written for a slave.

| Key | Values | Meaning |
|---|---|---|
| `type` | `simple`, `power`, `delayOn`, `delayOff`, `delayOnOff`, `plc` | Contact kind. Falls back to `simple`. |
| `state` | `NO`, `NC`, `SW`, `Other` | Normally open / normally closed / changeover / other. Falls back to `NO`. |
| `number` | integer | How many contacts this one element represents. |

Editor labels: *Simple*, *Power switch*, *Switch-on delayed*, *Switch-off delayed*,
*Switch-on and off delayed* for `type`; *Switch normally open*, *Switch normally closed*, *switch*, *Other* for `state`.

The editor's state list carries one extra entry, *PLC slave*, which is not a
state at all — picking it sets `type = plc` and `state = Other`, and disables
the type list. That is why `plc` appears in the `type` vocabulary but never in
the `state` vocabulary.

`number` is what makes a master's contact tally larger than its slave count —
see the `max_slaves` note above.

### Linking a contact by typing the ID of its device

Open the properties of a contact, tab **Cross-reference (slave)**. Above the
list of devices is a **Device ID** field. Type the ID of the coil or other
device the contact belongs to and press **Enter**. The same tab in the
**Selection properties** panel at the side has the field too: there Enter links
the contact at once. In the properties window a line says *Will be linked to
-K1.* and **Apply** makes the link.

![The Cross-reference (slave) tab of a contact: the Device ID field holds K1, above the list of devices](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/linking-device-id.png)

| You type | It finds |
|---|---|
| `K1` or `-K1` | every device labelled K1 |
| `+CP1-K1`, `=F1+CP1-K1` | the K1 of that location, or of that plant and location |
| nothing | the contact is unlinked |

* While you type, matching devices are suggested. Picking one links the contact.
* **Several devices with the ID**: *Several devices have the ID K1. Which one
  does this contact belong to?* The devices of the contact's own plant and
  location come first. QElectroTech never picks one itself.
* **No device with the ID**: a line under the field says so, and nothing changes.
* **A device that has all its contacts already** is asked about before the
  contact is linked. A contact its [device type](device_types) has no room for
  is refused, as from the list.
* Another ID moves the contact to that device in one undo step.
* PLC points, folio reports and pair cross-references do not have the field.

Added in PR [#2251](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2251).

### A contact that waits for its device

> **Status: pending.** This section describes
> [PR #2263](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2263),
> not yet merged. Nothing here works until that lands: check the PR before
> trying it in your own build.

Contacts are often drawn before their coil. Tick **Contacts wait for the device
of their ID** (*Project properties → General*, off by default), and a contact can
be given the ID of a device that is not drawn yet:

![A contact shows K2 on the drawing although no K2 is drawn yet; its Device ID field reads K2, and under it: No device has the ID K2 yet: this contact waits for it](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/linking-contact-waits.png)

* Type `K2` in the **Device ID** field while there is no K2. The contact shows K2
  on the drawing and waits.
* When **one** device gets the ID K2, the contact is linked to it. Undo takes
  back both together.
* **Delete a coil**, and its contacts keep its ID and wait, instead of losing it.
* When several devices have the ID, nothing is linked by itself. Press Enter in
  the **Device ID** field to choose one.
* Deleting a whole folio still clears its contacts, and a copied contact does not
  keep the ID it waits for.

### A contact drawn twice

A contact can also be drawn a second time on another sheet as a drawing only, a
*pair cross-reference*; the copy is linked to the same coil but is not counted in
its contact mirror. See
[Linking wires across pages](folio_links#11-star-folio-reports-and-pair-cross-references).

---

## 4. Terminal elements

```xml
<kindInformations>
    <kindInformation name="type">generic</kindInformation>
    <kindInformation name="function">phase</kindInformation>
</kindInformations>
```

| Key | Values | Editor labels |
|---|---|---|
| `type` | `generic`, `fuse`, `sectional`, `diode`, `ground` | Generic, Fuse, Sectionable, Diode, Ground |
| `function` | `generic`, `phase`, `neutral` | Generic, Phase, Neutral |

Both fall back to `generic`.

---

## 5. PLC masters

Setting a master's `type` to `plc` replaces the `max_slaves` and contact-group
controls with a PLC I-O table, serialised as a `<plcMasterData>` block inside
`<kindInformations>`: row height, break positions, per-column widths,
visibility, names and order, header and cell fonts, and a `<plcIOs>` list of
`<plcIO>` entries carrying `type`, `address`, `functionText`, `comment`,
`crossRef`, `terminalCount` and the terminal names.

No element in the shipped `10_electric` collection is a `plc` master.

For the workflow this data format supports — building the I/O table,
linking a slave to a specific entry, and what the linking UI actually
shows — see **[PLC modules](plc_modules)**.

---

## 6. Element information flags

These are **not** in `<kindInformations>`. They live in `<elementInformations>`
as ordinary `<elementInformation>` entries, and they are set per-element on the
diagram, not in the element editor:

```xml
<elementInformations>
    <elementInformation show="1" name="potential_isolating">true</elementInformation>
</elementInformations>
```

| Key | Applies to | Effect |
|---|---|---|
| `potential_isolating` | terminal elements | Stops electrical potential propagating through the terminal, so the two sides are numbered as separate potentials. |
| `auto_num_locked` | terminal elements | Terminal numbering skips this terminal instead of renumbering it. |
| `exclude_from_bom` | any element | Element is left out of the nomenclature / BOM export. |

**All three are compared against the exact string `"true"`.** `"True"`, `"1"`
and `"yes"` are all read as *not set*. The checkboxes in the element
information dialog always write `"true"`, so this only bites when a `.qet` file
is edited or generated by hand.

`exclude_from_bom` is filtered in SQL, in the `element_nomenclature_view`
definition in `sources/dataBase/projectdatabase.cpp`.

### Auxiliary blocks

An element carries four auxiliary information blocks, `auxiliary1` through
`auxiliary4`, each with its own `description_`, `designation_`,
`manufacturer_`, `manufacturer_reference_`, `machine_manufacturer_reference_`,
`supplier_`, `quantity_` and `unity_` variants — for example
`manufacturer_reference_auxiliary2`. They are intended for accessories sold
with a component (auxiliary contact blocks, coils, mounting kits) so that the
nomenclature can list them as separate line items against the same element.

Like contact groups, this is shipped and dormant: no project in the shipped
examples uses them.

---

## 6b. Copying linked elements

Copy and paste a coil **together with** its contacts (or a PLC master with its
slave I/O), or duplicate a whole sheet from the project panel's right-click
**Copy and paste**, and the copies are linked **to each
other**, as the originals are. The originals keep their own links, and no copy
links back to an original. Before
[PR #997](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/997) (merged 2026-09-23) every copy arrived unlinked.

If only one side is copied — the contact without its coil — the copy comes in
unlinked, as before: there is nothing in the paste for it to link to.

### Cut and paste that moves a symbol

By default a symbol that is cut and pasted is a copy like any other: a coil
arrives without its label, and its contacts lose it. Tick **Cut and paste keeps
the label and the links of an element** (*Settings → Configure QElectroTech →
General → Projects*, off by default) and cut and paste **moves** it instead:

* a coil, a contact or a folio report keeps its label and stays linked to the
  same symbols, also on another sheet of the project;
* wires that were cut with it keep their numbers;
* the label is kept whatever **Do not store the labels of items in the copy
  paste** says.

Only the **first** paste of a cut moves. A second paste of the same cut, a paste
into another project, and copy and paste make a copy as before. A terminal that
is cut still leaves its terminal strip.

Added in PR [#2260](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2260), asked for in
[discussion #1174](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/1174).

---

## 7. Quick reference

| I want to… | Set |
|---|---|
| make a coil that contacts cross-reference to | `link_type="master"`, `type = coil` |
| make a contact that attaches to a coil | `link_type="slave"`, `state = NO`/`NC`/`SW` |
| say a contact block holds three contacts | slave `number = 3` |
| cap how many contacts may attach to a coil | master `max_slaves = N` (**N counts slave elements**) |
| describe a coil's real contact budget | master `<slaveContactGroups>` |
| break a potential at a terminal | element info `potential_isolating = true` |
| keep a terminal's number during renumbering | element info `auto_num_locked = true` |
| move a coil to another sheet and keep its contacts | tick *Cut and paste keeps the label and the links of an element* (§6b) |
| hide an element from the parts list | element info `exclude_from_bom = true` |

---

See also: [Elements XML](elements_XML) ·
[kindInformations](elements_child_kindInformations) ·
[elementInformations](elements_child_elementInformations) ·
[definition attribute](elements_definition_attribute)

> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; by hand: a contact linked with the **Device ID** field in the side panel and its undo, the same in the window up to **Apply**, the suggestions, an ID no device has; a contact cut and pasted with the setting off and on. Read from source, not run: several devices with one ID, a full device, folio reports and coils cut and pasted). The sections about open pull requests: tried on builds of those branches, which is where their pictures come from.
> Earlier: checked against build `98d04e2a9` on 2026-12-14 (upstream master, build-fast of that tree; the paragraph on pair cross-references in section 3: read from source). The rest of the page has no receipt.

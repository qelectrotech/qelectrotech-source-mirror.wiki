# Connectors: plugs, sockets and their pins

A **connector** is a plug or a socket whose terminals are its **pins**. QElectroTech
has no separate connector object. A connector is a terminal strip with a different
**kind**, or a device drawn as a head symbol with child pin symbols (the usual way
to draw a motor plug). Both can be given a **device type** that says how many pins
the connector has, so QElectroTech can report pins you forgot to draw and plan
the pins nobody drew as spare rows.

Everything on this page is optional. A project without connectors is saved exactly
as before.

| Task | Section |
|---|---|
| Make a strip a plug or a socket | [1](#1-the-kind-of-a-strip) |
| Say how many pins a connector has | [2](#2-the-device-type-of-a-connector) |
| Check the pins | [3](#3-checking-the-pins) |
| Draw the pin plan | [4](#4-the-pin-plan) |
| A connector drawn as a head with its pins | [5](#5-a-connector-drawn-as-a-head-with-its-pins) |
| Cable sides and per-core destinations | [6](#6-cables-on-a-plan) |

---

## 1. The kind of a strip

The terminal strip editor (*Lists > Terminal block manager (DEV)*) has a **Kind**
box:

| Kind | Meaning |
|---|---|
| **Terminal strip** | An ordinary strip. The default. |
| **Plug** | The male side of a connector. Its terminals are its pins. |
| **Socket** | The female side of a connector. Its terminals are its pins. |

Changing the kind is one undo step, like changing the strip's name.

The kind is saved as one more information of the strip, `<information
name="kind">`, written only for a plug or a socket, so a project without connectors
saves the same bytes. An older QElectroTech reads a connector as a terminal strip.
A `.qetz` or `.qetdb` file keeps a connector's strip as XML, as it already does a
strip with a manufacturer.

The `qet_terminals` database view has a `strip_kind` column (`terminals`, `plug` or
`socket`) as its last column.

Added in #1933.

---

## 2. The device type of a connector

For a Plug or a Socket the editor shows a **Device type** row, with a **Choose...**
button and a **None** button. **Choose...** opens a list of the project's device
types. The type says which pins the connector has: it is the list of the pins
(`A1`, `A2`, `C1`...) of its terminal parts. Setting or clearing it is one undo
step. The row is hidden for a plain terminal strip.

How to make a device type is on **[Device types](device_types)**.

The type is saved only when set. The `qet_terminals` view gets a
`strip_device_type` column.

**Limit:** the type is found by the strip's name only, so two strips of one name in
different places would share it.

Added in #1943.

---

## 3. Checking the pins

*Project > Check device types...* reads a connector with a type as one device with
a set number of pins. It reports, without blocking anything:

| Report | Meaning |
|---|---|
| `X1: 5 of 6 pins drawn` | the connector's type has 6 pins and 5 are drawn |
| `Free pin: C2` | this pin of the type is not drawn |
| `Pin C1 is drawn twice` | two terminals carry the same pin |
| `X1 has no pin 7` | a terminal is drawn that the type does not have |

Terminal strips, and connectors without a type, are checked exactly as before.

Added in #1943.

---

## 4. The pin plan

*Edit > Add > Add a terminal plan* draws a plan of a strip on a sheet (see
**[Terminal strips](terminal_strips)**). A connector has its own layout, built in
code and not saved with the project:

![The pin plan of a plug XP1 of device type 56P6: a header with the name, Plug and the type, then six pin columns L1, L2, L3, E, C1, C2, the last two marked Spare](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/connectors-pin-plan.png)


- A **header** with the connector's name, **Plug** or **Socket**, and the device
  type, one per line.
- One row per pin. The pins the device type has but nobody drew follow the drawn
  ones as **spare rows**, marked **Spare** where a drawn pin says where it is drawn.
  A 6-pin socket with 4 pins drawn plans 6 rows, 2 of them spare.
- Pins drawn that the type does not have, or drawn twice, are still listed.

For the drawn pins, hover, double-click and PDF links keep pointing at the right
terminals. A strip that is not a connector is planned as before.

Added in #1944.

---

## 5. A connector drawn as a head with its pins

A connector does not have to be a strip. Many drawings use a **head symbol** with
child **pin symbols**, one per pin. Such a device gets the same pin plan, with each
pin's wires.

- *Add a terminal plan* lists these devices after the strips, as **-XP1
  (connector)**.
- The plan reads each pin of the type from the device's symbols and their wires.
  Pins drawn nowhere are spare.
- A device type counts as a connector if it has terminal parts with named pins, or
  if its informations say `connector` = `plug` or `socket`. That value gives the
  header's **Plug** or **Socket**. The device type file format does not change.

The list fills only when the project has a connector type. The plan is saved as
`<device uuid="..."/>` where a strip plan has `<terminal_strip uuid="..."/>`, which
an older QElectroTech does not draw.

**Left out:** cable-core targets and bridges in these plans, which are strip
terminal features.

Added in #1945.

---

## 6. Cables on a plan

These two options belong to every terminal strip plan, connector or not.

- **Cable sides...** in the strip editor places each cable **Below** (the default)
  or **Above** its strip. Shields, core labels and destination boxes follow the
  cable in all three drawing styles. The side is saved per cable and strip, and
  can be undone. Connector kind and device type are kept with the choices.
- *Configure QElectroTech > General > Appearance*, group **Drawing on the sheet**:
  **Show the destination terminal of each cable core in terminal strip plans**
  shows the device and terminal of each core in the destination box, for example
  `3 → K1:A1`.

Details are in **[Terminal strips](terminal_strips#10-added-15--26-november-2026)**.

Added in #1879, #1880.

---

## Limits

- A connector is a strip with a kind: it is not a separate part in the parts list.
- Connectors are planned from the device type's pins only; a connector with no type
  has no spare rows.
- The device type is matched by strip name.

---

## See also

- **[Terminal strips](terminal_strips)**: the strip editor, bridges and plans
- **[Device types](device_types)**: what a device is made of, and the check
- **[Conductors](conductors)**: wires, cables and junctions
- **[The project database](project_database)**: the `qet_terminals` view

> Checked against build `b49ce16c4` on 2026-11-27 (by hand: the screenshots and menu paths in the sections added on 2026-11-27 were taken on that build; the other details of those sections read from source).

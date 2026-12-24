# Circuit types: draw a circuit once, insert it many times

A machine often holds the same circuit many times: a motor starter, a valve
output, a sensor input. A **circuit type** is such a circuit, drawn once and
kept in the project. Each **instance** you insert is a full drawing of it with
its own designation and its own values, such as part numbers and ratings.

Added in PR [#2232](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2232). Nothing changes in a project that has no circuit type.

---

## 1. Type or template?

| | [Template](templates) (macro) | Circuit type |
|---|---|---|
| Where it is kept | a file in a collection, for every project | in the project |
| What changes per copy | labels, asked or renumbered when it is placed | the designation and any text you wrote as a variable |
| Sets of values | none | named value sets, such as `400 V 4 kW` |
| Does QElectroTech remember the copies | no | yes: it knows which type and value set each instance came from |

Use a template to carry a drawing between projects, and a circuit type for a
circuit that comes back many times in one project with other values.

---

## 2. The commands

All four are in **Edit → Circuit types**. They have no key of their own; give
them one in [Customising QElectroTech](customising).

| Command | What it does |
|---|---|
| **Make circuit type...** | makes a type of the selection. Needs at least one selected symbol |
| **Insert circuit instance...** | draws an instance on the sheet |
| **Detach from circuit instance** | the instance a selected symbol belongs to becomes ordinary drawing |
| **Circuit types...** | the window with the value sets and ports of every type |

---

## 3. Make a type

1. Draw the circuit once, as ordinary symbols and wires.
2. Where a text differs from one copy to the next, write a **variable** in it:
   `${name}`. For example the label `${designation}-Q1`, the part number
   `${breaker}` and the comment `${power} kW`.
3. Select the circuit and choose **Edit → Circuit types → Make circuit type...**
4. Give it a name. Two types of one project cannot have the same name.

The status bar says how many variables and ports the type has. What you
selected stays as it was, ordinary drawing: it is not an instance itself.

* **`${designation}`** is always there and is not listed as a variable: it is
  the designation you give each instance. Label the symbols of a type with it.
  An instance is **not** renumbered as a paste is, so a type whose label is
  plain `K1` gives every instance a `K1`.
* **Ports** are the terminals that have no wire to another symbol of the type:
  where the circuit meets the rest of the project. They are named after the
  symbol and its terminal, such as `-Q1:1`.
* Tables and terminal strip plans in the selection are left out of the type.

---

## 4. Value sets

**Edit → Circuit types → Circuit types...** lists the types at the left. The
**Value sets** tab has a row per variable and a column per value set. The
**Default** column is used when no set is chosen.

![The Circuit types window: the type Motor starter at the left, and its Value sets tab with the variables breaker and power, and the columns Default, 1.5 kW and 4 kW](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/circuit-types-value-sets.png)

* **Add value set...** asks for a name and adds a column, filled with the
  defaults.
* **Remove value set** removes the set whose column is selected. A set that an
  instance still uses is kept.
* The **Ports** tab lists the ports. The name in the first column can be
  changed.
* **Rename...** renames the type. **Delete** removes it, but not while the
  project has instances of it: detach those first.
* **OK** keeps the changes in one undo step, **Cancel** drops them.

---

## 5. Insert an instance

**Edit → Circuit types → Insert circuit instance...** opens a small window:

![The Insert circuit instance window: Circuit type Motor starter, Value set 4 kW, Designation A3, and the table of the values of this instance](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/circuit-types-insert.png)

* **Circuit type** and **Value set**. *(defaults)* takes the default values.
* **Designation**, for example `A3`.
* **Values of this instance**: the values of the chosen set. Type another value
  to give it to this instance only; it stays when you pick another set.

**OK** draws the circuit with its top left corner at the mouse, or in the middle
of the view when the mouse is not over the sheet. That is where you pressed
**OK**, so you will often drag it to its place: it arrives selected. It is one
undo step.

An instance is made of ordinary symbols and wires. Parts lists, wiring lists,
checks and exports read it like the rest of the drawing.

---

## 6. What it does not do yet

* **Changing a type does not redraw the instances already placed.** They keep
  the drawing and the values they were inserted with. New value sets count for
  instances inserted from then on.
* There is no command to change the drawing of a type: make a new one.
* Types are kept per project. To use one in another project, make it there too.

---

## 7. How it is saved

Types and instances are saved in a `<circuits>` section of the project, only
when the project has a type. Older versions open the project normally: the
instances are ordinary symbols and wires to them.

---

## See also

* [Templates](templates)
* [Device types](device_types)
* [Auto-numbering](autonumbering)
* [Symbols and parts](symbols_and_parts)

> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; by hand: a motor starter of three symbols made into a type with two variables and two ports, the **Value sets** and **Ports** tabs, two value sets, an instance A3 with the set 4 kW, and its undo. Read from source, not run: **Detach from circuit instance**, **Rename...**, **Delete**, **Remove value set** and what older versions do).

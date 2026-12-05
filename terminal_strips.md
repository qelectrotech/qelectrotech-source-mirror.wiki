# Terminal strips

A terminal strip in QElectroTech is a **separate object from the terminals
drawn on your sheets**. The sheet terminals stay where they are; the strip is a
list that references them, adds the terminals that exist only in the cabinet,
records levels and bridges, and can be drawn on a sheet as a strip plan.

> **Status: marked (DEV).** The menu entry is
> *Lists → Terminal block manager (DEV)*, and that label is in the shipped
> source. The feature works and its data is saved in the project file, but the
> developers have not declared it finished. Treat it as usable and evolving
> rather than settled.

Source: `sources/TerminalStrip/` — `terminalstrip.cpp`, `physicalterminal.cpp`,
`realterminal.cpp`, `terminalstripbridge.cpp`, and `ui/` for the editor.

---

## 1. The three objects

The model has three layers, and almost every confusion about terminal strips
comes from collapsing two of them.

| Object | Is | Example |
|---|---|---|
| **Terminal strip** | the whole strip | `-X1`, 24 terminals on a rail |
| **Physical terminal** | one block clipped onto the rail | position 7 on `-X1` |
| **Real terminal** | one electrical level within that block | the front level of position 7 |

A physical terminal is composed of **one or more** real terminals. One real
terminal is an ordinary single-level block. More than one means the block has
**levels** — a two- or three-tier terminal.

Levels are ordered back to front, from the mounting plate towards the cabinet
door:

```
mounting plate                                   door
      |                                            |
      |   +---+                                    |
      |   | 0 |  +---+                             |
      |   |   |  | 1 |  +---+                      |
      |   |   |  |   |  | 2 |                      |
      |   +---+  +---+  +---+                      |
      |                                            |
      |<---- one physical terminal, 3 levels ----->|
```

Level 0 is the back. That ordering is the same one the editor's *Level* column
shows and the same one bridging compares against.

### Real terminals that are not on any sheet

A real terminal does **not** have to correspond to a drawn terminal element. A
terminal you have reserved on the rail but not drawn — a spare, a future
connection, a manufacturer-supplied end block — exists in the strip as a real
terminal with no element behind it.

This is why a strip's terminal count can legitimately exceed the number of
terminal elements in your sheets.

Do not confuse these with the editor's **Independent terminals** list, which is the opposite case: terminals **drawn on a sheet**
that are **not in any strip yet**. Moving those into a strip is covered in
§2, *Moving drawn terminals into a strip*.

### The terminal elements on the sheet

The terminals the strip references are ordinary elements of type *Terminal
block*. Two things about them are set on the element, not in the strip
editor:

- **Their information fields.** A placed terminal element has the same
  information fields as any other element: besides label, designation,
  manufacturer, part number and supplier, also *Quantity*, *Unity*, *Width
  [mm]*, *Height [mm]*, *Depth [mm]* and the auxiliary blocks. Before
  [PR #1399](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1399)
  (merged 2026-10-08) a terminal offered only eight of them, so it could not
  be given a width or a quantity.
- **Whether wire properties cross the terminal.** By default both sides of a
  terminal are one potential, so a wire number or colour applied to the
  potential reaches the other side. **Function separation** keeps the sides
  apart (only the voltage / protocol still crosses), and per-terminal
  *Potential* values decide which terminals of a multi-terminal block stay
  joined. Both are described in
  **[Conductors](conductors)**, *Potentials through a terminal block*.

---

## 2. Creating and filling a strip

*Lists → Terminal block manager (DEV)* opens the editor window. It shows the
project's strips in a tree on the left, and the selected strip's terminals in a
table.

A strip carries five pieces of identification: **installation**, **location**,
**name**, **comment** and **description**. Installation and location are the
same concepts as a sheet's `plant` and `locmach` — a strip is addressed the same
way an element is.

Terminals reach a strip by being added to it, either from the drawn terminal
elements the project already has, or as free terminals you create in the strip
itself. The first case is described below.

### The Terminal manager window

The window is titled **Terminal manager**; opening a big project shows
*Reading folio n of m...* while it reads the sheets. It has no menus, only a
toolbar of icons (hover over one for its name):

| Button | What it does |
|---|---|
| **Add a terminal block** | asks for the new strip's **Plant**, **Location**, **Name**, **Description** and **Comment** (*Creation of terminal group*) and adds it to the project |
| **Remove terminal block** | removes the strip selected in the tree, without asking; Undo brings it back. Greyed out unless a strip is selected |
| **Reload** | reads the project's terminals again, after a change made on the sheets |
| **Assign free terminals**, **Re-group all terminals** | see [§9](#creating-strips-from-the-free-terminals) |
| Undo, Redo | the project's own undo steps, the same as in the main window |

On the left, the **Terminal strip explorer** lists the project's strips by
plant and location, and the terminals that are on no strip under
**Independent terminals**. **Expand all** and **Collapse all** unfold or fold
every level. Selecting a strip shows its terminals in the table (below);
selecting an independent terminal shows the free-terminal editor.

Edits in the table are not written straight away: **Apply** writes them,
**Reset** throws them away and reads the strip again.

### The terminal table

| Column | Meaning |
|---|---|
| Position | order on the rail |
| Stage | which tier of a multi-level block, 0 = back (this column was called *Level*) |
| Label | the terminal's number or name |
| Conductor number | the wire number arriving |
| Cross-reference | where the terminal is drawn |
| Cable | cable this terminal belongs to |
| Cable wire colour / number | the core within that cable |
| Type | generic, fuse, sectional, diode, ground |
| Function | generic, phase, neutral |
| Form | what the terminal is built as: see [A terminal's form and stage](#a-terminals-form-and-stage) |
| LED | whether the block carries an indicator |

Type and function come from the terminal element's own definition — see
**[Linking elements](element_linking)** for how an element declares them.

### Moving drawn terminals into a strip

> Drag and drop, and the tooltips that say why the button is greyed out, are in
> the **nightly builds from 1 October 2026** onwards
> ([#1198](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1198),
> [#1199](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1199)).
> Release 0.100 has the button only.

Every terminal element drawn on a sheet that is not yet in a strip is listed in
the tree under **Independent terminals**. Click any one
of them and the right-hand side shows **all** of them in a table, with the
move controls at the top right.

![The terminal strip manager with X2:10 selected in the tree under Independent terminals. The table on the right lists the free terminals, none of its rows is selected, and the Move to list and its ✓ button are greyed out](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-free-terminals.png)

**Selecting a terminal in the tree does not select it in the table.** The tree
item you click only opens this page. Both ways of moving work on what is
selected **in the table** (or, for a drag, on what you drag). In the picture
above, X2:10 is selected in the tree but no row of the table is, so the button
is greyed out.

There are two ways to move terminals into a strip.

**1. The button.** Select one or more rows in the table (Ctrl+click or
Shift+click for several), choose the strip in **Move to**,
and click the ✓ button next to it.

**2. Drag and drop.** Drag the terminals onto a strip in the tree on the left:

| Drag from | What moves |
|---|---|
| the table | every selected row |
| the tree, under *Independent terminals* | the terminal you drag, one at a time |

Drop them on the strip itself, or on any terminal already in that strip. They
are added after the strip's existing terminals, and the strip is then
selected, so you see the result straight away:

![After dragging X2:11 and X2:12 from the table onto strip XT1: the tree shows them under XT1 after X2:1, and the strip's table lists X2:1, X2:11 and X2:12 at positions 0, 1 and 2.](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-after-drop.png)

Either way, the move is **one undo step**: the undo button in the manager's
toolbar puts every terminal of that move back.

#### When the button is greyed out

Hover over it: the tooltip says why. When more than one reason applies, it
names the most basic one first.

| Situation | Tooltip | What to do |
|---|---|---|
| The project has no strip yet | *The project has no terminal strip: create one with the + button* | create a strip with the **+** button at the top left of the manager |
| You changed cells in the table (shown in yellow) and have not applied them | *Apply or cancel the current changes before moving* | click **Apply** or **Reset** at the bottom first |
| No row of the table is selected | *Select the terminals to move in the table* | select the rows to move |

A drop is refused, and nothing moves, in the same pending-changes case, and
whenever it is not over a strip or one of its terminals. Moving reloads the
table, which would throw away changes not yet applied; that is why both the
button and the drop wait for **Apply** or **Reset**.

#### Not possible by dragging

- taking terminals back out of a strip, or moving them from one strip to
  another — the strip's own page has a **Move to** list for that, which
  includes *Independent terminals*;
- changing the order of terminals within a strip.

---

## 3. Grouping, levels and sorting

Two operations change the shape of the strip rather than its contents:

- **Grouping** takes several real terminals and makes them levels of one
  physical terminal. That is how you tell QET "these three are one three-tier
  block", not three blocks.
- **Ungrouping** reverses it, giving each real terminal a block of its own.

Sorting sets the order of physical terminals on the rail. Both are undoable —
the module has its own undo commands for grouping, sorting, level changes,
bridging and colour.

---

## 4. Bridging

A bridge (comb, jumper) links terminals that must be at the same potential.
QET's rules are strict, and knowing them saves guessing why the bridge button
is greyed out. To be bridgeable, the selected real terminals must:

1. number **at least two**;
2. all belong to **this** strip;
3. all be at the **same level** — you cannot bridge a front level to a back one;
4. be **consecutive** on the rail;
5. belong to **different physical terminals** — the levels of one block are not
   bridged to each other;
6. include **at least one terminal that is not already bridged**.

Fail any of the six and the operation is refused rather than partially applied.

Bridges carry a colour, chosen from a fixed palette — red, blue, white, dark
grey, black — with **dark grey** the default. The colour is a drawing
convention, not electrical meaning; use it consistently across a project and it
reads as documentation.

---

## 5. Drawing a strip on a sheet

A strip can be placed on a sheet as a graphical item. What gets drawn is
governed by a **layout pattern**, a named, reusable set of geometry: header
rectangle and text orientation, spacer, per-level terminal rectangles, terminal
and cross-reference text height, position and orientation, font, and the
diameter and vertical offsets of the bridge dots.

Layouts are managed per project, so a house style can be defined once and
applied to every strip.

**The drawing supports up to four levels.** The layout pattern holds four
terminal rectangles and four bridge-point offsets. The data model itself does
not impose that limit — a physical terminal can hold more real terminals than
the drawing has rows for. If you build five-level blocks, the model will keep
them; the strip plan will not show them all.

---

## 6. How it is stored

Strips live in the project file, not in the sheets:

```xml
<project>
    ...
    <terminal_strips>
        <terminal_strip>
            <terminal_strip_data uuid="{…}">
                <informations>
                    <information name="installation">…</information>
                    <information name="location">…</information>
                    <information name="name">-X1</information>
                    <information name="comment">…</information>
                    <information name="description">…</information>
                </informations>
            </terminal_strip_data>
            <layout>
                <!-- one entry per physical terminal, each listing its
                     real terminals in level order -->
            </layout>
            <terminal_strip_bridge>…</terminal_strip_bridge>
        </terminal_strip>
    </terminal_strips>
</project>
```

Empty identification fields are omitted rather than written blank, so a minimal
strip's XML is short.

Real terminals are stored by the **uuid of the element** they refer to. On load,
the strip is reconnected to the project's terminal elements by that uuid; real
terminals with no element are rebuilt as free terminals. This is the usual
consequence of identity being element-based: an element that loses or changes
its uuid loses its place in the strip.

---

## 7. What to expect, honestly

- The feature is labelled **(DEV)** in the interface. Its data is saved and
  reloaded, but its scope is still moving.
- The strip is a **view over** your terminals plus the ones only it knows about.
  It does not renumber your sheets and does not create terminal elements.
- Terminal renumbering is a **separate** feature — see `auto_num_locked` in
  **[Linking elements](element_linking)** for how to exempt a terminal from it.
- Nothing in the shipped example projects uses terminal strips, so there is no
  worked example in the box to copy from.

---

## 9. Bridges, labels and the editor (added 15 Oct – 1 Nov 2026)

### Drawing a bridge

*Edit → Add → Draw a bridge* draws a bridge over terminals: **every terminal the
line crosses becomes one of its connections**. A dialog, **The bridge over n
terminals**, shows how many terminals were recognised (and any sheet
references on the way to the next sheet) and has two pages:

| Page | Controls |
|---|---|
| **New bridge** | **Terminals this bridge may hold** (*Unlimited* allowed), **Line width**, **Name** (to tell this bridge from the next), **Bridge colour** |
| An existing bridge | join the line to a bridge already there; **Hide bridges which are full** and **Hide bridges with fewer free places than terminals recognized** narrow the list |

A bridge lies across **one** terminal strip and cannot hold more terminals than
its limit. If a change would break either rule you get **That bridge cannot be
built** and the bridge keeps the length it had. A bridge can pass over a sheet
reference, so its voltage **carries over the sheets**. Bridges can be copied and
moved, and each change is an undo step.

**Saving as `.qetdb`:** bridges are kept in `.qet`, `.qetz` and `.qetdb` files; see
[The one-file project](qetdb_project_file#4-bridges).

*Project → Show terminal strip bridges between their terminals* joins two
bridged terminals that stand side by side in a row with a line on every folio.

### Strip labels

*Project → Show terminal strip labels at their first terminal* puts each strip's
label at its first terminal on every folio; it moves with that terminal.

### Creating strips from the free terminals

In the **Terminal manager** window:

| Button | Does |
|---|---|
| **Assign free terminals** | Adds the free terminals to the strips named after their labels (`X1:2` goes to the strip `X1`), creating the strips when needed. Terminals already assigned to a strip are never touched. Asks for confirmation. |
| **Re-group all terminals** | Does the same, and also moves every terminal whose label prefix, or plant and location, no longer matches its strip. Existing strips are never re-sorted. Asks for confirmation. |

### The editor

* **Cable** columns: **Cable**, **Color / wire number of the cable**, and
  **Target**. Target holds the installation, location and label (BMK) of the
  piece the cable lands on past this strip, one line per field.
* The ordering button sorts the terminals the way the drawing is laid out and
  brings the bridges drawn there in with them. What the drawing brought is
  read-only in the editor: change it in the drawing.
* A bridge set in the editor alone asks first: **A bridge of your own** - it is
  set there only and is not added to the drawing, where bridges belong.
* **Add spare terminals** adds a number of terminals at once, optionally
  numbered (**Prefix**, **First number**) and optionally copying the type,
  section, width, colour and manufacturer of a chosen terminal.

### Terminal labels on the drawing

In the symbol editor, a terminal's **Terminal name** group has **Show name** and
text properties, so the label and the number can be drawn apart.


## 10. Added 15 – 26 November 2026

### Terminal block manager tidy-up

*Lists > Terminal block manager (DEV)*:

- **Terminal blocks only.** Corners and T-junctions are of the terminal kind, so
  they used to show up among the independent terminals, mostly without a label,
  and the import could sort them into strips. They only join wires on the sheet,
  so they are left out now. A T-junction is told by its three terminals (as for
  *Show as a dot*); one that has a label still counts as a terminal block.
- **Independent terminals open their table from their own entry.** Before, the
  table showed only after a click on one of the terminals below it. A terminal
  block without a label says what it is and on which sheet, instead of an empty
  line with an icon.
- **Folding is kept.** Moving terminals into a strip reloads the tree, which used
  to unfold every strip. The tree now keeps what you folded. **Expand all** and
  **Collapse all** sit above it.
- **The table of the independent terminals sorts** by a click on a heading, up or
  down, in natural order (`X1:2` before `X1:10`). The table of a strip is left as
  it is: its order is the physical order of the terminals, with their groups and
  bridges.
- **OK** sits next to **Apply**: OK applies and closes the window, Apply applies
  and keeps it open.

Added in #1833.

### A terminal's place from its structure box

When the project lets `%{plant}` and `%{location}` take the place of the
structure box or sheet around an element (*Project properties*: **Elements
without their own plant or location show those of their structure box or
folio**), the terminal strips use that same place:

- **Assign free terminals** puts terminals inside a box into the strip of the
  box's plant and location. `X1:1` and `X1:2` inside a box `+VD1` go to strip
  `+VD1 X1`, and `X1:3` outside goes to `X1`.
- The **Target** of a strip shows the place of the symbol the cable lands on, so
  a symbol inside a box shows the box's location.

Without that setting nothing changes: the strips use the terminal's own plant and
location. A terminal's own value always wins over the box's.

Added in #1863.

### Cable ends at the strip

In the cable list, all the terminals of one strip count as one end of a cable,
named after the strip (`-X1` to `M1`, not `-X1:1` to `-X1:2`). See
**[Conductors, section 17](conductors#17-cables)**. Added in #1826.

### A row that does not run through the symbol's origin

Strip labels and bridges assume that the row of a strip runs through the terminal
symbol's origin. A symbol whose origin lies on one of its connection points has
its row elsewhere. A terminal symbol can now say at which height its row runs,
with the kind information `row_y` (in the symbol's coordinates):

```xml
<kindInformations>
  <kindInformation name="type" show="1">terminal</kindInformation>
  <kindInformation name="row_y" show="1">10</kindInformation>
</kindInformations>
```

The strip label stands beside that height, bridges run along it, and the reading
order of the strip uses it. Without `row_y` the row runs through the origin, as
before, so existing symbols do not change. Added in #1798.

### Wires above the strip

*Configure QElectroTech > General > Appearance*, group **Drawing on the sheet**:
**Draw the wires of a terminal strip above it, like its cables below it**.

With it, a strip draws the wires that end at it above itself, one stub per wire,
the way it draws cables below. What the wire is made of is written at the foot of
the stub, and where it lands at its top (for example `12K1:A1`). A terminal with
a twin sleeve gets one stub per wire, spread over its width. All stubs of a strip
are as long as the stub of a cable plus the room the longest writing needs, so the
targets stand at one height; the writing shrinks to the room between two stubs.
Both drawing styles (schematic and realistic) get it. Cores of a cable are left
out, since the cable is drawn below the strip. Added in #1812.

### Cable side and core destinations

- **Cable sides...** in the terminal block manager's strip editor lets you place
  each cable above or below its strip. A dialog, **Cable sides**, lists each cable
  with **Below** or **Above** (Below is the default). Shields, core labels and
  destination boxes follow the cable in all three drawing styles. The side is
  saved per cable and strip and can be undone. A strip with no cables says so.
  Added in #1879.
- *Configure QElectroTech > General > Appearance*: **Show the destination terminal
  of each cable core in terminal strip plans**. A plan normally shows one
  destination device for the whole cable. With this option the existing
  destination box shows the device and terminal of each core, for example
  `3 → K1:A1` and `12 → K1:A2`. It follows the assigned core across folio
  reports and lists both ends when the core branches. Off by default; it works
  on both cable sides. Added in #1880.

### Connectors

A strip can be given a **Kind** of **Plug** or **Socket** to plan a connector's
pins. See **[Connectors](connectors)**. Added in #1933, #1943, #1944, #1945.


## 11. Added 26 – 30 November 2026

### A terminal's form and stage

Besides its **Type** (generic, fuse, sectional, ...) and **Function**, a
terminal symbol can say what it is **built as**, its **Form**. A multi-level
terminal can also say which **Stage** of its block it is.

| Form | Drawn in the strip plan as |
|---|---|
| Not specified | the drawing as it has always been |
| 2-conductor feed-through terminal | one wire hole on each side |
| 3-conductor feed-through terminal | two wire holes on top, one below |
| 4-conductor feed-through terminal | two wire holes on top, two below |
| Multi-level terminal | a block with stages (see below) |
| Sectionable terminal | the knife of a sectionable terminal |
| Fuse terminal | the fuse holder |
| Terminal block | nothing of its own: the block is too variable to draw |
| Sensor/actuator terminal | two wire holes on each side; thinner than the others when it has no **Width** |
| Pluggable terminal | the opening under the terminal is drawn as a rectangle |

![A strip drawn in the Realistic (push-in) style: terminals 1 to 3 with two, three and four wire holes, 4 a fuse, 5 a sectionable terminal, 6 a pluggable terminal with a rectangle below, 7 a thin sensor/actuator terminal, 8 to 10 one block of three stages](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-forms.png)

A terminal with no form, or a project saved before this existed, loads and draws
exactly as before. The fuse and the sectionable form draw their holder or knife in
both drawing styles of the strip.

**Where to set them.** Select a terminal symbol on a sheet and open its
properties (double-click it, or use the selection panel on the right). A terminal
symbol has a page called **Terminal** with **Type**, **Function**, **Form**,
**Stage**, **Section (mm²)**, **Width (mm)**, **Manufacturer**, **Color** and **LED**.
This page appears only on terminal symbols. It is a different page from the
**Terminals** tab that every symbol has, described in
[Symbols already on the sheet](placed_symbols#6-the-names-of-a-symbols-terminals).

![The Terminal page of a terminal symbol's properties: Type, Function, Form set to Multi-level terminal, Stage 1, Section, Width, Manufacturer, Color, LED](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-terminal-page.png)

**In the terminal block manager** (*Lists → Terminal block manager (DEV)*). The terminal table of a strip has a **Form**
column and a **Stage** column, and the side panel beside the table has the
**Form** and **Stage** fields for the selected rows (pick the rows, change the
field, then **Apply**). The terminal table of the independent terminals has a
**Form** column too. **Stage** is only open for a multi-level form. A block of
several stages shows as one position with a row per stage.

![The Stage column of a strip: positions 0 to 6 are single terminals, position 7 is one block with stages 0, 1 and 2](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-manager-stage.png)

![The Form column of the same strip: 2-, 3- and 4-conductor feed-through, fuse, sectionable, pluggable and sensor/actuator terminals](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-manager-form.png)

**Stage.** The **Stage** list (*0 (PE)*, *1*, *2*, *3*) is only open when the form
is **Multi-level terminal**; any other form takes the stage back to 0. Choosing
the multi-level form moves the stage to 1 at once.

**How stages make a block.** The stages of one block follow one another, foot
first: 2, 1, 0 or 0, 1, 2. When you set a stage, the terminal joins the block of
the terminal just before it in the strip if its number continues that block
(one lower than its lowest stage, or one higher than its highest, and not
already taken). A number that does not continue it starts a block of its own. A
terminal that is on no strip yet but whose label asks for one (`X1:5` for the
strip `X1`) is put into that strip, which is created if it does not exist. The
manager's **Assign free terminals** and **Re-group all terminals** use the same
rule, so terminals imported with stages come out already grouped. Leaving the
multi-level form takes the terminal out of its block.

The stage is saved with the strip and with the symbol, so a copy of a symbol
keeps it. Terminals with no stage chosen keep the number of their position.

**Bridges.** A bridge lies at one stage only. If the line of a bridge crosses
terminals of different stages, QElectroTech refuses it with *The line crosses
terminals of different stages (...). A bridge lies at one stage only: draw it
along one stage.*

### The strip's name, installation and location as a text

A text on a terminal symbol can show where that terminal sits. Three sources
are added to the **Terminal number** one, both in the symbol's text list on the
sheet (the **Source of text** choice **Element information** in the selection
panel) and in the symbol editor's text field:

| Source | Variable | Shows |
|---|---|---|
| **Terminal strip** | `%{terminal_strip}` | the name of the strip, for example `X1` |
| **Terminal strip installation** | `%{terminal_strip_installation}` | the strip's installation |
| **Terminal strip location** | `%{terminal_strip_location}` | the strip's location |

They can be mixed in a composite text, for example
`=%{terminal_strip_installation}+%{terminal_strip_location}-%{terminal_strip}`
shows `=Plant 0+Cabinet 0-X1`.

* The text is empty while the terminal is not in any strip.
* It changes by itself when the terminal is moved into or out of a strip, or the
  strip is renamed.
* The values are read from the strip each time and never saved in the file, so
  existing projects are not changed. A symbol that already stores its own
  property called `terminal_strip` keeps showing that value.
* They exist for terminal symbols only.


---

## 12. Added 1 – 5 December 2026

### Bridges join the circuit

(PR [#2053](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2053), issue #2048)

Until now a bridge was documentation: two terminals joined by a bridge were not
one potential, so each wire kept its own number and an edit made to one wire's
potential stopped at the terminal. A project setting changes that. It is **off by
default**, and with it off nothing behaves differently from before.

| Where | What to do |
|---|---|
| **Project** menu | **Bridges join the circuit** (a tick entry; one undo step) |
| **Project → Project properties → General** | the check box **Bridges join the circuit**. Hover text: *Terminals joined by a bridge share one potential: one wire number, and potential-wide edits cross the bridge. Off: a bridge is documentation only.* |

Ticked, terminals joined by a bridge count as connected, as if a wire ran
between them. This holds for the bridges you make with the **Bridge** button of
the terminal strip editor and for those you draw with *Draw a bridge* (section 9).

| What changes | How |
|---|---|
| **Wire number** | the wires on a bridged group of terminals share one number |
| **Edits to the whole potential** | with *Apply properties to all conductors of this potential* ticked (see [Conductors](conductors)), the function, voltage / protocol and colour you set on one wire reach the wires on the other side of the bridge |
| **Two numbers meeting** | a new bridge between wires numbered, say, `101` and `205` asks which number to keep, with the same chooser a new wire shows. Only the number changes, in the same undo step as the bridge. **Cancel** builds no bridge. Two potentials of the same number, or one number against none, ask nothing |
| **Existing projects** | ticking the box renames nothing; numbers change only when a bridge is next built or a potential edited. The file gets `<bridge_potential join="true"/>` only when the box is ticked, and an older QElectroTech ignores it |

What it deliberately leaves out:

* A terminal with **Function separation** ticked is never joined: QElectroTech
  cannot tell which side of such a terminal the bridge sits on.
* No question is asked when a bridge comes from dragging a terminal onto a bridge
  line, stretching a line, pasting, or a script.
* A wire marked **Block global overwrite** is skipped by these edits as it is by
  every other potential-wide edit (see [Conductors](conductors#block-global-overwrite)).
* A bridge keeps its drawing: there is no separate line style for a joining bridge.

### The terminal list

*Lists → Add a terminal list* puts the terminals on a sheet as a table; see
[Reports and lists](reports_and_lists#the-terminal-list) (PR
[#2067](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2067)).

### Scripts

A script can now finish managing a strip, not only build it: rename it, take a
terminal out, set a terminal's type, ungroup, unbridge and draw the strip on a
sheet. See [JavaScript Scripting](scripting#terminal-strips) (PR
[#2050](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2050)).


---

See also: **[Symbols already on the sheet](placed_symbols#6-the-names-of-a-symbols-terminals)** (the Terminals tab) · **[Conductors](conductors)** — the wire properties, and the Cable field ·
**[Connectors](connectors)** ·
**[Linking elements](element_linking)** ·
**[Variables & formulas](variables)** ·
**[The project database](project_database)** ·
**[Reports and lists](reports_and_lists#the-terminal-list)** — the terminal list on a sheet ·
**[JavaScript Scripting](scripting#terminal-strips)**

> Checked against build `7d5728e20` on 2026-12-05 (by hand: the **Project** menu entry and the **Bridges join the circuit** box in *Project properties → General* were opened on that build and found unticked by default; the effect on wire numbers, the number question and the exclusions are taken from the program source and the PR). Sections 1–11: checked against build `3a06a1c6d` on 2026-12-01 and earlier.
> The Terminal manager window: checked by hand on build `7d5728e20` on 2026-12-05 (opened from Lists on `examples/industrial.qet`, toolbar and explorer seen); what Remove, Reload, Apply and Reset do read from source, `terminalstripeditorwindow.cpp`.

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
| Shield | ticked for the terminal that is the screen of a cable; its Cable cell can then be linked to a project cable: see [A shield linked to a cable](#a-shield-linked-to-a-cable) |
| Separator plate after | ticked when a separator plate is mounted after the terminal, between it and the next one: drawn in both styles of the plan |
| End stop after | ticked when an end stop is mounted after the terminal: see [An end stop after a terminal](#an-end-stop-after-a-terminal) |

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

The six rules are those of the **Bridging the terminals** button. A terminal can also
belong to several bridges at once, one per track: see
[Two bridges at one terminal](#two-bridges-at-one-terminal).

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
* The ordering button (**Automatic position**) sorts the terminals the way the
  drawing is laid out and nothing else. The bridges drawn on the folios are
  brought in by the **Set the bridges** button under it (see
  [Set the bridges](#set-the-bridges-a-button-of-its-own)). What the drawing
  brought is read-only in the editor: change it in the drawing.
* A bridge set in the editor alone asks first: **A bridge of your own** - it is
  set there only and is not added to the drawing, where bridges belong.
* **Add spare terminals** adds a number of terminals at once, optionally
  numbered (**Prefix**, **First number**) and optionally copying the type,
  section, width, colour and manufacturer of a chosen terminal.

### Terminal labels on the drawing

In the symbol editor, a terminal's **Terminal name** group has **Show name** and
text properties, so the label and the number can be drawn apart.

#### Terminals show their number only

On a row of terminals the name of the strip is often written once, and the
others show only their number. Tick **Terminals show their number only**
(*Project properties → General*, group **Display of the terminal labelling**, off
by default) and every terminal shows its number only.

A terminal whose **Show name** box was unticked, or ticked while the option is on,
keeps that choice: tick it on the first terminal of a strip to write the name
there. A terminal without a number, such as `PE`, keeps its name. The option can be chosen while the label and the terminal number are split. Labels in
lists, exports and numbering stay whole.

![Rows of terminals with the option on: the first of each strip shows its whole label, the others only their number](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-number-only.png)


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

The terminal list can also be saved as an **Excel workbook (.xlsx)**; see [Reports and lists](reports_and_lists#export-to-csv).

*Lists → Add a terminal list* puts the terminals on a sheet as a table; see
[Reports and lists](reports_and_lists#the-terminal-list) (PR
[#2067](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2067)).

### Scripts

A script can now finish managing a strip, not only build it: rename it, take a
terminal out, set a terminal's type, ungroup, unbridge and draw the strip on a
sheet. See [JavaScript Scripting](scripting#terminal-strips) (PR
[#2050](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2050)).


## 13. Added 5 – 14 December 2026

### Breaking a long strip into parts when it is placed

(PR [#2098](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2098))

A strip with many terminals is drawn wider than a sheet. A project setting now
breaks it into several drawings, each a **part** of the strip's terminals, when
it is placed. It is **off by default**; a project that never turns it on is
saved exactly as before.

*Project → Project properties → Terminal plan* has, at the top of the page, a
check box and a width:

![The top of the Terminal plan page of the project properties: the check box Break the terminal strip ticked, with a width of 200 px beside it](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-break-setting.png)

| Control | What it does |
|---|---|
| **Break the terminal strip** | off by default. Hover text: *A strip longer than the width below is placed as several drawings, each a part of its terminals. Without it the whole strip is always placed at once.* |
| width (in px) | the widest a part may be, from 50 to 5000 px. It shows 300 px until you change it, and is greyed out until the box is ticked. Hover text: *The width a part of a strip does not exceed. The break falls after the last whole terminal which fits.* |

* **Where the break falls.** A part takes terminals one after the other while the
  next one still fits in the width; the break comes after the last whole
  terminal that fits. A terminal wider than the width gets a part of its own. A
  strip that fits is a single part.
* **The style counts.** The two realistic styles draw wider terminals than the
  schematic one, so the same strip can break into more parts in them. The list
  below is worked out again when you change the **Drawing style** there.
* **Placed drawings never move.** Changing the width, or the point of the sheet
  a plan is placed at, does not touch a drawing already placed.
* **Saved as** a `<strip_break width="…"/>` element with the layout, written
  only while the box is ticked. A part is saved with the first terminal it
  draws and how many (`first`, `count`); a drawing of a whole strip carries
  neither, so older files read as the whole strip.

### Placing a terminal plan: the list

*Edit → Add → Add a terminal plan* opens **Place a terminal plan**. It replaces
the drop-down list this dialog used to be.

![The Place a terminal plan dialog with the strip =INST +CAB X2 broken into three parts, 1/3, 2/3 and 3/3, none of them placed yet](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-place-plan-dialog.png)

| Part of the dialog | What it does |
|---|---|
| **Terminal plans of this project** (table) | one line per part of every strip, in the order of the terminal block manager. Columns **Terminal plan** (installation, location and name of the strip, for example `=INST +CAB X2`), **Section** (`2/3` is the second of three parts, `1/1` a strip that is not broken) and **Placed** (*yes* or *no*) |
| **Search** | keeps the lines whose plan name contains the text, whatever its case |
| **Drawing style** | **Schematic**, **Realistic (push-in)** or **Realistic (screw)**; the style the plan is placed in |
| **Hide placed terminal strips** | leaves out the lines already placed |
| **Place all unplaced terminal strips** | places every line not placed yet, **each part on a new sheet of its own**, in one undo step (*Place the terminal plans*). The table is greyed out while it is ticked |
| **Position** | opens the nine-point picker (top, middle or bottom by left, centre or right) for where the plan goes on the sheet. The default is top left; it is not remembered between two openings |
| **Place** | places the selected line on the sheet you opened the dialog from, and closes the dialog. Greyed out when the line is already placed, or when nothing is left to place |

A line is **placed** when a plan already on a sheet draws terminals of that
part, so the dialog never places the same part twice. A connector drawn as a
device (see [Connectors](connectors)) is listed after the strips as
`-XP1 (connector)`, and is never broken. At a point on the sheet the plan keeps
a gap of 25 px to the drawing area, and one at the bottom keeps clear of a title
block at the bottom edge.

### Changing the drawing style of a placed plan

(PR [#2141](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2141), issue #2136)

The style could only be chosen when a plan was placed; changing it meant
deleting the plan and placing it again. Now right-click a plan on a sheet and
choose **Drawing style**:

![The right-click menu of a terminal plan on a sheet, with the Drawing style submenu open: Schematic ticked, Realistic (push-in) and Realistic (screw)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-drawing-style-menu.png)

* The style all the selected plans share is ticked. **Select several plans and
  every one switches in a single undo step** (*Change the drawing style of
  n terminal plan(s)*).
* The three entries are greyed out, and the submenu does not appear when
  nothing in it is usable, if the sheet is read-only, or if a selected plan is
  **one part of a strip broken at placement**. The break was worked out for the
  old style's width: place the plan again, and it splits for the new style.
* The style is saved in the `draw_style` attribute as before; nothing changes in
  existing projects.

### Two bridges at one terminal

(PR [#2103](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2103))

A terminal can now belong to more than one bridge, for example a shorting bridge
on `X2:1`–`X2:2` and an earth bridge on `X2:2`, `X2:4` and `X2:5`. Each bridge
lies on one of **four tracks**, numbered 1 to 4; in the strip table the four
narrow columns after **Stage** are those tracks, and a bridge is drawn in its
own colour on its track.

![The terminal table of strip X2 with X2:2 selected. Terminals X2:1 and X2:2 are joined by a grey bridge on track 1; X2:2, X2:4 and X2:5 by a green bridge on track 2](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-two-bridges.png)

Two buttons of the strip editor work on **one selected terminal** (they stay
idle with none or several selected). Both need your other edits applied first:
if any are pending you get **Unapplied edits**, *Apply your terminal strip edits
before editing a bridge.*

**Create a bridge...** adds a separate bridge at the selected terminal:

![The Create a bridge at X2:2 dialog: Track 3 and a grey colour on top, a list of the terminals of the strip with X2:2 ticked, and the message Select at least two terminals](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-create-bridge.png)

| Control | What it does |
|---|---|
| **Track** | only the tracks free **across the whole span of the ticked terminals**, bridges drawn on a sheet included. The list changes as you tick terminals |
| **Color** | the bridge colours (dark grey by default) and orange |
| list of terminals | the terminals at the same stage as the one you started from. The one you started from is ticked and cannot be unticked |
| **OK** | needs at least two terminals and a free track; otherwise the line under the list says why (*Select at least two terminals.*, *All four tracks are occupied across these terminals.*) |

The new bridge is one undo step (*Create terminal strip bridge*). With **Bridges
join the circuit** on (section 12) and different wire numbers on the terminals,
it asks which number to keep, as a bridge made with **Bridging the terminals**
does.

**Edit a bridge...** changes the bridges of the selected terminal:

![The Bridges of X2:2 dialog: a list of Track 1 with its terminals X2:1 and X2:2, and the terminals of the strip as check boxes](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-bridges-of-terminal.png)

* The drop-down lists every bridge of the terminal by track (*Track 1: X2:1,
  X2:2*), with its colour. Tick or untick terminals to change which it joins;
  the others stay as they are. Taking `X2:5` out of the earth bridge leaves the
  shorting bridge where it was.
* The drop-down is locked while you have an unsaved change in the list.
* A bridge **drawn on a sheet** is read-only here: the list is greyed out and the
  dialog says *This bridge is edited in the drawing.* **Go to drawing** shows it.
* **OK** is refused with *Another bridge occupies this track.* if the new set
  collides with another bridge; with fewer than two terminals it says *Select at
  least two terminals.* With **Bridges join the circuit** on, removing and adding
  terminals in the same go is refused (*Apply removals before adding terminals
  when bridges join potentials.*): do the removals first.
* One undo step (*Edit terminal strip bridge*).

**Bridging the terminals** and **Unbridge the terminals** work as before.

### Sorting asks about the bridges

(PR [#2143](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2143),
changed by [#2179](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2179))

**Automatic position** used to sort the terminals *and* bring the bridges drawn on
the sheets into the blocks, for every block of the project at once. #2143 added a
question to it, *Delete the existing bridges?*, because a bridge set in the
editor whose drawing had gone stayed for ever. Since #2179 the two are separate:
**Automatic position** orders the terminals of its block and **touches no bridge**,
and the question has moved to the **Set the bridges** button, below. A script's
`sortTerminalStrip` never asks and never rebuilds.

After a sort alone the bars keep the grooves they had; the grooves are worked
out when the bridges are set.

### Set the bridges: a button of its own

(PR [#2179](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2179))

![The buttons of the terminal strip editor: Automatic position, Set the bridges, Group the terminals and Ungroup the terminals, one under the other](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-set-bridges-button.png)

The **Set the bridges** button sits under **Automatic position** in the terminal
strip editor. It brings the bridges drawn on the folios into the terminal blocks,
and asks two things first:

1. **Delete the existing bridges?** (only when the block you are in has a
   bridge). The bridges the blocks hold are deleted once, **the ones set by hand
   included**, and rebuilt from the drawing. **No** (the default) keeps them and
   adds what the drawing has.
2. **Set the bridges**: *Set the bridges drawn on the folios in every terminal
   block of the project, or only in this one?* The answers are **Only this
   terminal block** (the default), **Every terminal block** and **Cancel**, which
   changes nothing.

![The Set the bridges question: Set the bridges drawn on the folios in every terminal block of the project, or only in this one? with Cancel, Only this terminal block and Every terminal block](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-set-bridges-question.png)

One undo (*Set the terminal strip bridges*) takes the whole run back, in every
block it reached, the bridges you had set by hand among them. What the drawing
brought is read-only in the editor.

### Deleting a terminal that a bridge joins

(PR [#2144](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2144))

Deleting a terminal symbol that a bridge of its block joins used to be refused
with a message, and a symbol that was deleted left its terminal in the block.
The message **Unable to delete the terminal** now ends with a question,
*Delete the selection anyway?* (No is the default).

* **Yes** deletes the symbol and takes its terminal out of the block. The
  bridge loses it (a bridge of five joins four), and a bridge left with one
  terminal is no bridge any more. One undo brings back the symbol, the bridge
  and the terminal, in the place it had.
* A terminal that is **a level of a multi-level terminal** is asked about as
  well, see the next section.

### Deleting a level of a multi-level terminal

(PR [#2178](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2178))

A terminal block of several levels used to refuse the deletion of one of its
symbols with a message that sent the reader to the terminal strip editor. The same
message **Unable to delete the terminal** now ends with *Delete them?* and three
buttons:

![The Unable to delete the terminal message ending with Delete them? and the buttons Cancel, Delete only the selected terminals and Delete the whole multi-level terminals](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-delete-multilevel-question.png)

| Button | What goes |
|---|---|
| **Delete only the selected terminals** | the selected symbols only. Each level that goes leaves its block, the other levels stay, and a block whose last level goes leaves with it |
| **Delete the whole multi-level terminals** | the selected levels **and the other levels of the same terminals, wherever they stand, even on other folios**, in the same undo step |
| **Cancel** (the default) | nothing |

* One undo brings every symbol back, and each level goes back to the place it had
  in its block.
* A deleted level's bridge is cleaned up the way it is for any deleted terminal:
  it loses the terminal (see above).

### A shield linked to a cable

(PRs [#2110](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2110) and [#2133](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2133))

In the strip table, tick **Shield** on a terminal that is the screen of a cable,
and its **Cable** cell becomes a drop-down of the project's cables.

* The first, empty entry keeps free text, as before. Choosing a cable **links**
  the shield to it: the cell shows the cable's name, and when the cable is
  renamed the shield follows, in the manager and on the plan. A cable with no
  name, or one whose name is shared, is listed with its uuid in brackets.
* The shield uses **no core**: its **Cable wire colour / number** cell is empty
  and cannot be edited.
* Typing a name in the cell instead, or unticking **Shield**, removes the link.
  A cable name typed by hand and existing projects behave as they did.
* If the linked cable is deleted, the terminal goes back to the cable name and
  target that were typed by hand before; with none typed, both cells are empty.

### A wire that ends on a folio report is named by what is beyond it

(PRs [#2130](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2130) and [#2142](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2142))

A wire that is no core of a cable and ends on a folio report (an arrow to
another sheet) used to be named by the report itself, or by nothing, so the stub
of the wire on a plan (*Draw the wires of a terminal strip above it*, section
10) had no target, and the **Internal target** column of the
[terminal list](reports_and_lists#the-terminal-list) was empty. It is now named
by where it really goes, as a core of a cable already was:

* The name is looked up at the **far side of the linked report**: the report's
  partner, then the wires there. A chain of reports is followed, and one that
  leads back to where it came from ends instead of circling.
* A report with nothing beyond it, a dead end, does not end the search: the
  other wires of the point are tried, and **a device's name wins** over the
  name of a dead end.
* **One name per wire**: where several devices are found, the **first in the
  drawing** names the wire, the topmost and then the leftmost. It no longer
  depends on the order of the wires in the file, so the name does not change
  when the file is saved again.
* A terminal of a strip is named by its label (`X3:29`); anything else by its
  device and terminal (`K1:A1`).
* A report linked to nothing, or to a partner with no wire of its own, gives
  nothing to go on: the wire is named as before. Cables keep their targets.
  Saved files are untouched; only the name shown in the plan and the lists
  changes.

### An end stop after a terminal

A strip often carries more than one group on one rail, for example the
phase terminals of `X1` in two groups held apart by an end stop. Until now the
plan could only draw end stops at the two ends of the strip
(*End stops* in the layout of the realistic styles). Issue #2136 asked for one
between the groups.

In the terminal table, tick **End stop after** on the last terminal of a group
and press **Apply**. One undo takes it back.

| Plan style | What is drawn |
|---|---|
| Realistic (push-in) and Realistic (screw) | the same end stop as at the ends of the strip, between the terminal and the next one. The plan grows by the width of the end stop, 8 mm at the scale of the plan |
| Schematic | a black bar over the joint of the two terminals, wider and longer than the line of a separator plate. The plan keeps its width |

* **After the last terminal.** When the strip already has end stops at its ends,
  an end stop ticked after the last terminal is not drawn a second time. A plan
  broken into parts (see [Breaking a long strip into parts when it is placed](#breaking-a-long-strip-into-parts-when-it-is-placed))
  works the same way for the last terminal of each part, which ends with an
  end stop of its own.
* **Multi-level terminals.** The box is on every level's row; ticked on any one
  of them, the end stop is drawn after the whole terminal, as the separator
  plate is.
* **Saved** in the terminal's information as `terminal_end_stop`, like the
  separator plate (`terminal_separator`). The file format does not change, and
  older versions keep the value without drawing it.
* **Not yet:** the end stop is not counted in the parts list, and scripts cannot
  set it.

### The clamping point of each wire

A terminal symbol with several connection points, for example a three-conductor
feed-through terminal, has one clamping point per connection point. Issue #2136
asked to see which clamping point each wire lands on. QElectroTech numbers them
from 1, in the order of the symbol's connection points: top to bottom, then left
to right. This is the order `%{conductor_text_N}` and the project database
already use. Nothing is saved: the number is worked out from the wire's
connection point each time (PR
[#2238](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2238)).

| Where | What you see |
|---|---|
| Terminal block manager | a read-only **Clamping points** column, after **End stop after**: each wire with its clamping point and where it goes, `1: G1:+, 3: B3:1` |
| Terminal list (table on a sheet, CSV and Excel export) | a **Clamping point** column with the same text. It is not in the default columns: pick it by hand, so lists made before it keep their columns |
| Terminal plan | with the setting below on, each wire drawn at its clamping point and numbered |

**In the plan.** *Configure QElectroTech > General > Appearance*, group
**Drawing on the sheet**: **Draw each wire of a terminal strip at its clamping
point**. It is off by default, and it works together with **Draw the wires of a
terminal strip above it, like its cables below it** (see
[Wires above the strip](#wires-above-the-strip)), which must be on too.

With both on:

* **Each wire stands at its own clamping point.** The width of a terminal is
  shared into one place per clamping point, after the cables, and each wire
  takes its own. A free clamping point leaves its place empty. Two wires on one
  clamping point share its place.
* **The writing at the top of a wire starts with its number**: `3: K1:A1`. A
  wire with nothing else to say shows just its number, `3`.
* **Realistic styles: the wires leave from the terminal's own entries.** When the
  terminal's **Form** (see [A terminal's form and stage](#a-terminals-form-and-stage))
  has as many wire entries as the symbol has clamping points, the points of the
  top entries are drawn above the terminal and the others below it. On a
  3-conductor feed-through terminal, points 1 and 2 are on top and point 3 is
  below; on a 4-conductor or sensor/actuator one, 1 and 2 on top, 3 and 4 below.
  Any other form, and no form, counts as one entry on top and one below: on a
  symbol with two connection points, point 1 is on top and point 2 below. The plan grows
  under the strip for these wires, and the cables drawn under the strip move
  down past them.
* **Schematic style:** every wire is drawn above the strip, at its place.

![A terminal strip X1 with the setting on, Realistic (push-in) style: the first terminal is a 3-conductor feed-through terminal; its wire on clamping point 1 leaves from the top ("1: X1:2"), its wire on clamping point 3 from the bottom ("3: X1:2"), and the next terminal's wires are numbered 2 and 3 at the top](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-clamping-realistic.png)
![The same strip in the Schematic style: both wires of the first terminal above the strip, "1: X1:2" and "3: X1:2", each at its own place](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-clamping-schematic.png)

When a wire is on a clamping point the symbol does not have, for example a
block of unknown size, the wires of that terminal are spread evenly over it, as
with the setting off.

In the realistic styles, when the form's entries do not match the symbol's
clamping points (a 4-conductor form on a 3-point symbol, or a 3-point symbol
with no form), the wires keep their places but are all drawn at the top, as in
the schematic style.

**Things to know.**

* The writing on a wire is shrunk to the room between it and the next wire, the
  same rule as without the setting. With one place per clamping point the wires
  of a crowded terminal stand closer together, so their writing is smaller than
  that of a terminal with one wire.
* A plan grows when its wires go down from the strip. If it ends up past the
  edge of the sheet, move it. Printing and exporting ask first, unless
  **Warn about items outside the sheet** (on the same page of the settings) is unticked; it
  is ticked by default.
* The setting is the program's, not the project's: turn it off and every plan is
  drawn as before. The file is the same either way.
* A clamping point is the number of the connection point, not the name the
  symbol may give it (`A1`, `14`).

### The internal and the external side of a terminal

> **Status: pending.** This section describes
> [PR #2283](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2283),
> not yet merged. Nothing here works until that lands: check the PR before
> trying it in your own build.

A terminal joins the inside of a cabinet to the outside. QElectroTech guesses
which wire is on which side: every plain wire is internal, every cable external.
Tick **Terminals have an internal and an external side** (*Project properties →
General*, off by default) to say it yourself.

* The **Terminals** tab in the properties of a terminal gets a **Side** column:
  **Automatic**, **Internal**, **External** or **Jumper**. It works for several
  selected terminals at once, with undo.
* **Automatic** takes the side the symbol gives the point, else the guess above.
* The terminal list follows the sides, and has two more columns to pick:
  **External target** and **Jumper**.
* A plan draws the internal side above the strip and the external side below it,
  in every style. The wires of a terminal stay where they were until one of its
  points has a side.
* A **Jumper** point wired to a device alone, and to no terminal, counts as
  internal.

![The same strip X1 as two plans with the option on: the internal side is drawn above the strip and the external side below it, cables and plain wires alike](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-sides.png)

![The Terminals tab in the properties of terminal X1:1 with the new Side column between Name and Drawing](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-side-column.png)

### Long texts in a plan

Two texts of a terminal plan are cut off when they are long. Each has a setting
in *Settings → Configure QElectroTech → General → Appearance*, off by default:

| Setting | What it does |
|---|---|
| **Write the cross-references of a terminal or connector plan on one line** | the references on the terminals shrink, all to the same size, until the longest fits, so the short ones get smaller too. One that is too long even in the smallest size is broken over lines, and the others keep their size. This is for layouts that write them upright, as the default one does. Off, a long one is broken over lines that the terminal cuts off |
| **Shrink the name in the header of a terminal or connector plan until it fits** | the installation, the location and the name are written smaller when they are too long. Off, a word that is too long is cut off |

A header that fits stays as it is. A plan on the open sheet changes when you press
**OK**.

![A plan with both settings on: the names in the header and the cross-references are whole](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-strips-long-texts.png)

### One terminal block drawn on several folios

A terminal block with four clamping points can have two of them drawn on one
folio and two on another. Each folio has its own symbol, and QElectroTech used
to count them as two terminals. **Join** them, and they are one: one place in
the strip, on the plan and in the numbering, with several drawings.

**Join by hand.** Select the rows in the terminal table and use the buttons
under the group buttons:

| Button | What it does |
|---|---|
| **Join as one terminal block** | the other selected terminals become further drawings of the one highest in the strip |
| **Unjoin the terminal block** | the further drawings become terminals of their own again |
| **Join terminals with the same label...** | lists the terminals of this strip that share a label, such as `7: 1 further drawing(s)`, and joins them if you say yes |

Each is one undo step. The cross-reference cell of the terminal lists where the
other drawings are.

**Join by label, for the whole project.** Tick **Project → Join terminals with
the same label** (off by default). It joins what it finds in every strip, and
from then on terminals are joined when they are assigned to a strip. Unticking
it unjoins nothing.

**Say which clamping points a symbol shows.** Give each symbol its own in the
**Clamping points** field of its properties: `3,4` or `3-4`, in the order of its
connection points. Empty means 1, 2 and so on. The numbers are those of
[The clamping point of each wire](#the-clamping-point-of-each-wire).

* **Cannot be joined:** a spare terminal, a terminal with a bridge on it that
  would become a further drawing, a terminal with several levels as a further
  drawing, and terminals of two strips.
* In the project database, the last column of `qet_terminals`, `drawing_of`,
  names the terminal a drawing belongs to.
* An older version opens the project and shows a joined drawing as one more
  level of the block. Saving it there drops the join.

Added in PR [#2244](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2244) (issue
[#2136](https://github.com/qelectrotech/qelectrotech-source-mirror/issues/2136)).

### Joining a terminal from the folio

You can also join from the drawing, without opening the terminal strip editor.
Right-click a terminal symbol and choose **Join to a terminal block...**, or use
the same entry in **Edit > Symbols**. In the right-click menu it is there only
when there is a block to join.

1. **Choose the block.** The list has the blocks of the symbol's own strip, or of
   every strip when it is in none, with **Drawn at** and **Clamping points
   taken**, and **Stage** when a block has several levels. A block with the same label comes first. **Filter** shortens
   the list.
2. **Check the clamping points.** The field proposes the ones still free, for the
   connection points with a wire first. A note says when a point is already taken,
   or when the block has fewer free points than the symbol needs.
3. Leave **Give this symbol the label of the terminal block** ticked if both
   should read the same, and press **Join**.

![The window Join to a terminal block: a filter, one block -X2:3 of strip X2 drawn at 1-C2 with clamping points 1,2 taken, the proposed clamping points 3,4 and the ticked box Give this symbol the label of the terminal block](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-join-from-folio.png)

It is one undo step.

Added in PR [#2302](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2302).

### Where the other symbols of a terminal block are

**On the folio.** A text of a terminal symbol can say where the other symbols of
its block are, for example `2-C5, 3-C8`. Choose **Other drawings of the terminal**
as the text's element information, or put `%{terminal_strip_other_drawings}` in
a composite text: `see %{terminal_strip_other_drawings}`. It follows when a
symbol is moved, joined or deleted and when folios are added or reordered.

**In the terminal plan.** Tick **Show where each wire of a joined terminal block
is drawn in terminal strip plans** in *Configure QElectroTech → General → Appearance*, with the wires
drawn above the strip. Each wire of a joined block then has the place of its
symbol behind it: `K1:A1 (12-C4)`. It is off by default.

![Block 3 of the terminal plan X2 with four wires above it: 1: -S1 (1-C2), 2: -K1 (1-C2), 3: -S2 (2-C5) and 4: -K2 (2-C5)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminal-plan-other-drawings.png)

Added in PR [#2301](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2301).

### Scripts

A script can list a strip's bridges, create one on a free track, read and set the
default font size and terminal width of the plan, draw a plan in a given style
and change the style of a plan already on a sheet (PRs
[#2111](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2111),
[#2141](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2141)).
See [JavaScript Scripting](scripting#terminal-strips).


---

See also: **[Symbols already on the sheet](placed_symbols#6-the-names-of-a-symbols-terminals)** (the Terminals tab) · **[Conductors](conductors)** — the wire properties, and the Cable field ·
**[Connectors](connectors)** ·
**[Linking elements](element_linking)** ·
**[Variables & formulas](variables)** ·
**[The project database](project_database)** ·
**[Reports and lists](reports_and_lists#the-terminal-list)** — the terminal list on a sheet ·
**[JavaScript Scripting](scripting#terminal-strips)**

> Checked against build `7db09e37a` on 2026-12-25 (the branch of #2283, only the two sentences on wires without a side and on a jumper point to a device: the first read from source, the second by ctest `tst_terminalsides`). #2301 and #2302 are merged since the check below. Nothing else on the page re-checked.
> Checked against build `5e424a6f0` on 2026-12-25 (upstream master; *Joining a terminal from the folio* and *Where the other symbols of a terminal block are* are about open pull requests, tried by hand on a local build of that master with pull requests #2276, #2301, #2302 and #2303 merged in: a symbol joined, which is one entry in the undo list, the text on the folio, the places in the plan). Nothing else re-checked.
> Checked against build `5e424a6f0` on 2026-12-25 (upstream master; by hand: the two boxes for long texts in a plan are there and off by default; ctest `tst_stripplantexts` for the sizes, run on the same files). Nothing else on the page re-checked.
> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; **Project → Join terminals with the same label** seen in the menu; the rest of *One terminal block drawn on several folios* read from source). The sections about open pull requests: tried on builds of those branches, which is where their pictures come from. *Terminals show their number only* is merged since (PR #2270, master `e33fb5708`): which terminals keep their name is covered by ctest `tst_terminallabeldisplay`, run on the same files.
> *The clamping point of each wire*: checked against upstream master `e0af28145` (PR #2238 merged) on 2026-12-21: test `tst_terminalclamping`, and the two pictures exported from a test project with both settings on, in both styles. Every label read from the source (`generalconfigurationpage.ui`, `terminalstripmodel.cpp`, `terminallistrows.cpp`). Not looked at by hand in the program: the manager column and the list column picker.
> *An end stop after a terminal*: checked against the PR #2235 build `b57f2a567` on 2026-12-21 (test `tst_terminalendstop`, and plans of `examples/cabinet_layout_3d.qet` exported in both styles with and without the box ticked; the column ticked through the table in the test, not by hand). Labels read from the source.
> Checked against build `7e82f9b88` on 2026-12-19 (the Excel pointer only; the text for this change from the export run by hand on that build, see the CLI reference; the save dialogs read from source). Earlier: checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand in the program: the terminal strip editor with the **Set the bridges** button under **Automatic position**, its scope question (on a block with no bridge, so the first question *Delete the existing bridges?* was not seen), and the **Unable to delete the terminal** question with three buttons after pressing Delete on one symbol of a two-level terminal. Read from source, not run: what each of the three delete answers and each scope answer does, the undo steps, the *Delete the existing bridges?* question, and that sorting leaves the bridges alone (`terminalstripeditor.cpp`, `setstripbridgescommand.cpp`, `qetdiagrameditor.cpp`).
> Earlier: checked against upstream master `98d04e2a9` (build-fast of `/home/user/qet-wiki-dec1`) on 2026-12-14. Section 13 by hand on that build: the **Break the terminal strip** box ticked at 200 px in *Project properties → Terminal plan* and **Place a terminal plan** opened on a 21-terminal strip (three parts, `1/3` to `3/3`; one part placed, `1/1`, with the box off); the **Drawing style** submenu of a placed plan; **Create a bridge...** and **Edit a bridge...** on `X2:2` with two bridges at it; the **Delete the existing bridges?** question from **Automatic position**. Every label and default read from the source. Not run by hand: the shield link (read from `terminalstripmodel.cpp`), the question before deleting a bridged terminal (`qetdiagrameditor.cpp`), the report naming (`realterminal.cpp`).
> Earlier: checked against build `7d5728e20` on 2026-12-05 (by hand: the **Project** menu entry and the **Bridges join the circuit** box in *Project properties → General* were opened on that build and found unticked by default; the effect on wire numbers, the number question and the exclusions are taken from the program source and the PR). Sections 1–11: checked against build `3a06a1c6d` on 2026-12-01 and earlier.
> The Terminal manager window: checked by hand on build `7d5728e20` on 2026-12-05 (opened from Lists on `examples/industrial.qet`, toolbar and explorer seen); what Remove, Reload, Apply and Reset do read from source, `terminalstripeditorwindow.cpp`.

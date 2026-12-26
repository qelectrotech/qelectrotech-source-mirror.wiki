# Conductors (wires)

A **conductor** is the line joining two element terminals. It is the object you
place most and configure least, and its properties dialog carries about twenty
fields — several of which exist only to fill a column in an export, and two of
which currently do nothing at all.

This page is the reference for those fields: what each one does, where it is
stored, and which export reads it. For a walkthrough of *drawing* wires, see
**[User manual → Drawing Wires & Conductors](user_manual)**.

---

## 1. Two kinds of conductor

Every conductor is one of two types, and the choice changes which half of the
properties dialog applies.

| Type | Shows | Used for |
|---|---|---|
| **Multi-wire** (default) | a line with a **text label** | ordinary multi-line schematics, one conductor per wire |
| **Single-line** | a line with **symbols** — phase ticks, earth, neutral — and no text | single-line (one-line) diagrams, where one line stands for a whole circuit |

Switching type does not lose the other type's settings: both are stored, and
only the relevant half is drawn.

---

## 2. Where a conductor's settings come from

There are three levels, and they are separate places in the interface. A new
conductor takes the sheet default; changing that default does not rewrite
conductors already drawn.

| Level | Where | Applies to |
|---|---|---|
| Application default | **Preferences → New project** | conductors in projects you create from now on |
| Sheet default | the sheet's properties dialog | conductors drawn on that sheet from now on |
| One conductor | double-click the conductor, or the **Selection properties** panel (below) | that conductor only |

To change many existing conductors at once, select them and use
**[Search & Replace](search_and_replace)**, which edits conductor properties in
bulk.

### Editing in the Selection properties panel

The **Selection properties** panel, on the right
of the editor, can show the selected wire's properties, so you can change them
without opening the dialog. It is **off by default**. Turn it on in
**Settings → Configure QElectroTech → General → Appearance** with **Show the properties of a selected conductor in the Selection properties panel**.

With it on, select a wire, or click its number, and the panel shows the same
fields as the dialog.

- A change applies when you leave the field, press Enter or tick a box. Each
  change is one undo step.
- **Apply properties to all conductors of this potential**
  (*Apply properties to all conductors of this potential*), above the fields,
  sends each change to every wire of the same potential, as the dialog's box
  of the same name does. The panel remembers this box between sessions, unlike
  the dialog.
- If the wire is changed elsewhere (the dialog, undo, the colour button), the
  panel updates to match.

#### Older builds: Enter could switch the wire to single-line

Fixed on 1 October 2026 by
[PR #1204](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1204).
In builds made before that, pressing **Enter** in a text field of the panel
(Function, Section...) could also untick the **Multiline** box around it:
the wire became single-line and gained phase, neutral and earth symbols. Any
edit in the panel could also change a **dash size** of 1 to 2.

On such a build, leave a field with **Tab** or by clicking elsewhere rather
than Enter, and check the wire type after editing; **Ctrl+Z** undoes the
change. Builds with the fix change only the fields you edit, and Enter just
applies the field.

#### Editing several wires at once

Select several wires, by clicking with **Ctrl** or by drawing a box across
them. A box that also catches the wire numbers is fine: a selected number
counts as its wire. A line above the fields says how many wires are selected.

**Only the fields you change are applied**, to every selected wire. Setting
the function on ten wires gives all ten that function, and each keeps its own
number, cable, section and the rest.

What the fields show:

- A **text field the wires do not agree on** (Function, Section, Cable,
  Tension / protocol...) is blank, with the hint **Several values**
  (*Several values*). Type a value and every selected wire takes it, even if
  some already had it: on a 1.5 mm² wire and a 2.5 mm² wire, typing `1.5`
  in Section gives both 1.5 mm².
- A text field they all agree on shows that value.
- Every other field (colours, sizes, checkboxes, alignment) shows the value of
  the **first wire**: the one highest on the sheet, and of those the leftmost.
- **Text** (the wire number) is locked while several wires are selected,
  since the same number on all of them would make duplicates. To give a whole
  potential one number, select one of its wires and tick *Apply to all
  conductors of this potential*.

| You do | Every selected wire | Untouched |
|---|---|---|
| set **Function** to `24V DC` | gets function `24V DC` | its own number, cable, section, colour... |
| set **Section** to `2.5`, then **Function** to `PWR` | gets both, as two undo steps | everything else |
| tick *Apply to all conductors of this potential*, then edit | every wire of every selected wire's potential gets the edited field | each wire's other fields |

Each edit is one undo step for all the wires.

Limits:

- Fields other than text fields are not marked when the wires differ. To give
  every wire the first wire's colour or size, change it to something else and
  back, or use the dialog on each wire.
- A blank "Plusieurs valeurs" field cannot be used to empty the field on every
  wire: leaving it blank changes nothing.
- Selecting wires together with symbols or texts leaves the panel empty,
  as it does for any mixed selection.

---

### Block global overwrite

(PR [#2071](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2071), with the follow-ups that fixed the mixed selection and new wires)

*Apply properties to all conductors of this potential* is on by default and copies every field over, so a colour, section or label you set on one wire is lost as soon as another wire of the same connection is edited. **Block global overwrite** marks one wire so that edits coming from another wire leave it alone.

![The bottom of the conductor properties dialog: Apply properties to all conductors of this potential and Block global overwrite are both ticked](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/terminals-wires-block-overwrite.png)

* **Where.** The check box **Block global overwrite**, under *Apply properties to all conductors of this potential*, in the conductor properties dialog and in the Selection properties panel. It is off by default, so a project that does not use it is unchanged. Hover text: *An edit made on the whole potential leaves this conductor alone. The other conductors of the potential are edited as usual, and no other conductor is blocked.*
* **What a blocked wire does.** It is skipped by an edit of its whole potential, by an edit that crosses a function-separated terminal block, by a bridge when [bridges join the circuit](terminal_strips#bridges-join-the-circuit) is ticked, and by a wire number typed on another wire of the potential. It still takes an edit made on it directly.
* **The mark stays on its wire.** It is never copied to another wire, and a wire drawn onto terminals whose wires are blocked does not inherit the block.
* **Selection properties panel, several wires.** The box shows a dash (partly ticked) when the selected wires disagree. One click blocks every selected wire, the next click unblocks them; a click on a ticked box unblocks. Only a click on the box itself changes the block, so editing another field never gives one wire's block to the others.
* **Undo** takes the tick back with the edit.
* **Saved** with the wire as `block_global_overwrite="true"`, written only for a blocked wire, so older files open and save unchanged.

What still writes over a blocked wire: the colour tool, **[Search & Replace](search_and_replace)**, scripts, and automatic numbering. They put their values on every wire as before. The wire keeps its tick while they do.

---

### Potentials through a terminal block: function separation

A **terminal block** element (an element whose type is *Terminal block* in the
element editor) joins its terminals: the wire on one side and the wire on the
other side are one potential. *Apply properties to all conductors of this
potential* therefore copies a wire number, a function or a wire colour straight
through the terminal block.

Often that is not wanted: the two sides of a terminal carry different wire
numbers, colours or cross-sections. Tick **Function separation** and the
terminal block keeps its two sides apart:

- in the element editor, for every use of the symbol: **Edit → Edit element
  properties**, group *Terminal block element*;
- or for one placed terminal block: its properties, tab *Information*. The box
  is shown only for terminal block elements.

With function separation on, every conductor property stays on the side it
was edited on — **except Voltage / Protocol**, which still crosses, because it
describes the electrical node rather than one side of it. When you change the
voltage / protocol of a wire with *Apply properties to all conductors of this
potential* ticked, the wires on the other side of a separated terminal block
get the new voltage / protocol and nothing else. The same goes for the
Selection properties panel with that box ticked, for
**[Search & Replace](search_and_replace)**, and for scripts. Only a real change
of the voltage / protocol is passed on: editing another field never touches
the far side's voltage.

The box was called *Potential separation* until
[PR #1456](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1456)
(merged 2026-10-14), and nothing crossed at all, not even the voltage. It is
still stored as the element information `potential_isolating`, so existing
symbols and projects keep their setting.

#### Several terminals of one block on one potential

A terminal block symbol with more than two terminals (a two-level terminal,
or one with two connection points per side) may need some of its terminals
joined and others kept apart. Each terminal has a **Potential** field in the
element editor (select the terminal; the field is under *Type*). With function
separation on, terminals that share the same, non-empty value stay connected
to each other, and the others are separated. Left empty on every terminal,
all of them are separated, as before. Without function separation the field
has no effect: every terminal of the block is connected.

For example, a two-level terminal with terminals 1 and 2 on the upper level
and 3 and 4 on the lower one: give 1 and 2 the potential `A`, 3 and 4 the
potential `B`, and tick *Function separation*. Wires on 1 and 2 are one
potential, wires on 3 and 4 another.

The value is saved on the terminal in the `.elmt` file, as
`potential="A"` (see [terminal](elements_description_child_terminal)). Since
[PR #1396](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1396)
(merged 2026-10-08).

## 3. The properties, field by field

Stored in the `.qet` file on each `<conductor>` element, under the attribute
named in the last column.

### Identification and documentation

| Field | What it is | XML attribute |
|---|---|---|
| **Text / number** | the wire number shown on the diagram | `num` |
| **Formula** | the expression the number is derived from, for auto-numbering | `formula` |
| **Function** | free text: what the wire is *for* | `function` |
| **Voltage / Protocol** | free text: voltage or bus protocol, e.g. `24VDC`, `Profibus` | `tension_protocol` |
| **Wire colour** | free text **naming** the physical wire colour, e.g. `BN`, `bleu` — not the colour it is drawn in | `conductor_color` |
| **Wire section** | free text: cross-section, e.g. `1.5mm²` | `conductor_section` |
| **Cable** | free text | `cable` |
| **Bus** | free text | `bus` |

> **Cable and Bus are stored but unused.** They are saved to the project, come
> back on reload, and appear in the dialog — but nothing reads them: no export,
> no report, no drawing. Fill them in if you want the data recorded for later;
> do not expect them to show up anywhere yet.

### Appearance

| Field | What it does | XML attribute |
|---|---|---|
| **Colour** | the colour the line is drawn in | `color` |
| **Two-colour** | draws the line in two alternating colours | `bicolor`, `color2` |
| **Dash size** | length of each colour segment when two-colour is on | `dash-size` |
| **Style** | solid, dashed, dotted, dash-dotted | `style` |
| **Thickness** | line width | `condsize` |

### The label

| Field | What it does | XML attribute |
|---|---|---|
| **Show text** | draw the number, or hide it | `displaytext` |
| **One text per sheet** | show the number **once per potential per sheet**, on the longest conductor of that potential, and hide it on the rest | `onetextperfolio` |
| **Size** | text size, default 9 | `numsize` |
| **Text colour** | — | `text_color` |
| **Rotation** | angle for the label on horizontal and on vertical runs, default 0° and 270° | `horizrotatetext`, `vertirotatetext` |
| **Alignment** | where the label sits relative to the line | `horizontal-alignment`, `vertical-alignment` |

Conductors joined through elements form a **potential** — an equipotential net.
"One text per sheet" is what stops the same wire number being repeated a dozen
times along one potential.

The setting that counts is the sheet's own, in the sheet's properties
(*Activate the option text by potential*). Since
[PR #1191](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1191) (merged 2026-10-01) the drawing follows it as soon as you
press OK: unticking shows the hidden wire texts, ticking hides the repeats.
Before, nothing changed until each wire was edited or the project reopened,
which made the option look broken (bugtracker #344). The project's own
setting, under the project properties' Conductors tab, still only applies to
sheets created afterwards.

### Single-line mode

Only drawn when the type is single-line:

| Field | What it draws | XML attribute |
|---|---|---|
| **Phases** | that many phase ticks across the line | `phase` |
| **Neutral** | the neutral symbol | `neutral` |
| **Earth** | the earth symbol | `ground` |
| **Protective conductor (pen)** | the PEN symbol | `pen` |

---

## 4. What feeds which export

This is the practical answer to "why is this field here". Blank fields become
blank columns.

**`--export-cables`** — the from-to wiring list, one row per conductor. The
menu entry **Project → Export the wiring diagram** writes the same CSV file.
The save dialog also offers **Excel workbooks (*.xlsx)** (and `--export-cables project.qet wiring.xlsx` writes one), as do the conductor-number export and `--export-wires`; every cell is text, so wire numbers like `1-2` or `01` stay as written. See [CLI reference](cli_reference#excel-workbooks-from-the-list-exports).

| Column | Comes from |
|---|---|
| Page | the sheet the conductor is on, as its number is shown on the sheet |
| Component 1 / Terminal 1 | the element and terminal at one end |
| Component 2 / Terminal 2 | the element and terminal at the other end |
| Tension / Protocol | **Voltage / Protocol** |
| Wire colour | **Wire colour** (the text field, not the drawn colour) |
| Wire section | **Wire section** |
| Function | **Function** |
| Cable | **cable** — last column, in the nightly builds from 1 October 2026 onwards ([#1197](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1197)); release 0.100 does not have it |

A wire drawn through a sheet report (an arrow to another sheet) is one row,
not two. Its fields are taken from both halves: written once when the halves
agree, both values separated by a comma when they do not. That is when each
report of the linked pair has exactly one wire. With several wires on a side,
the drawing does not say which is wired to which, so each wire gets its own
row ending at the report ([#1184](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1184)).

**`--export-wires`** produces the conductor-number list.

**`--export-wiring`** produces a from-to list too, but from the **project
database** rather than the document — and the database's `conductor` table
stores only the two terminals and the wire number. None of the documentation
fields above exist in it, so this export cannot carry tension, wire colour,
section or function. If you want those columns, use `--export-cables`.

See **[CLI reference](cli_reference)** for the commands, and
**[Building a nomenclature query](nomenclature_query)** for the BOM/summary
builder.

### Seeing the list without exporting it

**Project → Wiring list (database)** shows the same from-to list in
a window, one row per conductor:

| Column | |
|---|---|
| **Wire** | the wire number |
| **Component 1 / Terminal 1** | the element and terminal at one end |
| **Component 2 / Terminal 2** | the element and terminal at the other end |
| **Sheet** | where the conductor is |

Rows are ordered by sheet, then by wire number — numeric wire numbers first in
numeric order, so `9` comes before `10`, then anything non-numeric as text.

Two things this window tells you that the CSV does not:

- It **refreshes the database before querying**, so a wire number you changed
  earlier in the session is already in the list.
- It **counts what it left out**. A conductor whose end is not attached to any
  element cannot appear in a from-to list, and the window says how many were
  excluded rather than presenting a short list as if it were complete. If that
  number is not zero, something on a sheet is not connected to what you think.

Being database-backed, it carries the same limitation as `--export-wiring`: no
tension, wire colour, section or function columns, because the database does
not store them.

---

## 5. A note on cables

> **Update:** cables have since been added; see [section 17](#17-cables). The note below describes the **Cable** field of a conductor and is kept for that.

QElectroTech has **no cable object**. There is no cable in the data model, no
cable table in the project database, and no way to group several conductors
into one cable and give it a designation, a type or a core count.

What exists is smaller than the name suggests:

| Thing | What it really is |
|---|---|
| The **cable** field on a conductor | free text, stored and reloaded; written as the last column of the wiring list export (nightly builds from 1 October 2026), and readable from a **[script](scripting)** |
| The **`--export-cables`** command | the from-to wiring list — one row per *conductor*, not per cable |

So a conductor can record which cable you intend it to belong to, and that text
survives in the file, but nothing inside QElectroTech collects conductors into
cables, checks core counts, or draws a cable list. **[Search &
Replace](search_and_replace)** does not cover the field either, so renaming a
cable means editing each of its wires.

### Getting a cable list from a spreadsheet

Until QElectroTech has a cable list of its own, the wiring list export gets you
most of the way:

1. **Give each wire its cable name.** Double-click the wire to open its
   properties and type the name in the **cable** field, for example `W1`.
   The name is saved with the project.
2. **Export the wiring list:** **Project → Export the wiring diagram**
   (*Export the wiring diagram*), or on the command line:

   ```bash
   qelectrotech --export-cables project.qet wiring.csv
   ```

3. **Open the CSV in a spreadsheet** (the separator is a semicolon) and sort
   or filter on the last column, **Cable**. Each cable's wires are then
   together, with both ends of each wire, its colour and its section. Counting
   the rows per cable gives the number of cores used.

Wires with no cable name have an empty last column; filter them out, or sort
them to the end.

Discussion [#956](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/956)
is about a real cable model inside QElectroTech; the export above is what works
today.

---

## 6. Routing and paths

A conductor routes itself between its two terminals. Drag any segment to shape
it by hand, and that shape is saved with the project.

**Ctrl+K — "Reset conductors"** discards hand-routing on the
selected conductors and recalculates their paths automatically. It is the way
out of a tangle, and it is not undoable by re-dragging — the original shape is
gone.

Hand-routed shapes are stored as explicit segments. If a stored shape no longer
matches where its terminals are — because something moved without the path
being updated — QElectroTech quietly discards it on load and re-routes
automatically. The drawing looks fine; the hand-routing is lost.

The same happens when a stored segment length is not a usable number — a
project file damaged by an outside tool or a disk error, with `nan` or `inf`
where a length should be. The conductor is routed automatically on load and
the file saves normally from then on. The storage format is described in
**[conductors (XML)](project_diagram_child_conductors)**.

### Keep the path of automatic wires in the file

A wire nobody reshaped is saved as its two ends only, and each version of
QElectroTech draws its route again on opening. When a new version routes wires
better, an old drawing can therefore look a little different in it.

Tick **Save the path of wires drawn automatically** (*Project properties →
General*, off by default) to save these wires with the path they are drawn
along. A later version then draws them the same way.

* The saved path is used while the ends of the wire are where they were saved.
  Moving a symbol routes its wires again, as always.
* **Reset conductors** (Ctrl+K) routes the selected wires with the version you
  are using.
* The file grows a little: about 5 % for a `.qet`, 2 % for a `.qetz`.
* Older versions open the project and draw the wires their own way; they drop
  the saved paths when they save.

Added in PR [#2236](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2236).

### Keep the route when a symbol moves

When you move a symbol, the change is shared among all the lines of a wire you
shaped by hand. Corners far from the symbol move too, and if the symbol passes to
the other side of the one it is wired to, your shape is lost.

Tick **Keep the route of a wire when a symbol moves** (*Project properties →
General*, off by default). Only the part up to the first corner then changes; the
other corners stay where you put them. If the symbol passes that corner, the next
line is pushed ahead. Undo gives the old route back. Turning the setting on
redraws nothing, and a wire nobody shaped is routed anew either way.

![A wire shaped by hand between the lamps H1 and H2, after H1 was moved with the setting on: the corners far from H1 are where they were](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-keep-route.png)

Added in PR [#2279](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2279).

---

## 7. Colouring quickly

The **Conductor color** swatch on the **Diagram**
toolbar colours every selected conductor in one click:

1. Select the conductors: one, several, or **Ctrl+A** for the whole sheet.
2. Open the swatch and pick a colour.

The menu lists the colours electricians name — Noir, Marron, Gris, Bleu,
Vert, Rouge, Orange, Violet, Blanc (*black, brown, grey, blue, green, red,
orange, violet, white*) — then the custom colours you picked this session under
*Recently used*, then **Other color…** for the full colour dialog. The colours are now IEC 60757 codes with names (section 10).

What it does:

- **Whole wires, not segments.** A wire split into several segments by
  junctions is recoloured along its whole electrical potential, as the
  properties dialog does.
- **One undo step** for the whole selection.
- **The next wire too.** The picked colour becomes the colour of the next
  conductor you draw. With nothing selected, picking a colour only does that.
- **Nothing is saved as a setting.** The colour lives on the conductors it was
  applied to; the recent list is forgotten when QET closes.

The swatch is greyed out when no sheet is open or the project is read-only.

**F2** still opens the colour picker for exactly one selected conductor, and
does nothing with several selected or none.

**Double-click a colour to apply it.** In the colour dialog opened by **F2** or
by *Other color…*, a double-click on a colour picks it and closes the
dialog, as OK does; a single click still only selects it
([PR #1172](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1172), merged 2026-09-30). This works where QElectroTech uses
Qt's own colour dialog — always on Windows. Where the desktop's own dialog is
shown instead (macOS, and Linux desktops such as GNOME or KDE), nothing
changes.

For bulk changes across sheets by
some other criterion, use **[Search & Replace](search_and_replace)**.

There are **no named conductor presets**. A project has a single default set of
conductor properties, not a library of named ones; the request for that is
[issue #461](https://github.com/qelectrotech/qelectrotech-source-mirror/issues/461).
Older documentation referring to a "project conductor list" describes something
that does not exist.

### White wires on a white folio

A white wire cannot be seen on a white folio. Tick **Outline white and very pale wires in black** in *Settings > Configure QElectroTech > General > Appearance* (group **Drawing on the sheet**) and QElectroTech draws a thin black line under every wire that is lighter than 85 %.

![The same folio region with every wire set to white and the setting off: the wires cannot be seen](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-outline-light-wires-off.png)

![The same region with the setting on: each white wire has a thin black outline](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-outline-light-wires-on.png)

* It applies on the screen, when printing and in every export.
* It is **off by default**. It is kept in the application's settings, not in the project, so it changes nothing in project files.
* Dashed wires keep their gaps. Selected and highlighted wires are not outlined. A junction dot on an outlined wire gets a black ring.
* Not covered: a border colour or width of your own, DXF output, and a wire whose second colour is white while its first is dark.

Added in #2014.

---

## 8. Automatic behaviour while you draw

| Setting | Where | What it does |
|---|---|---|
| **Automatic creation conductor (s)** | **Project** menu / toolbar | when you place an element whose terminals land on existing ones, wires them up for you |
| **Automatic disconnection of conductor(s)** | **Project** menu / toolbar | placing an element on an existing conductor splits it and connects both halves |

Both are per project, and both are toggles you can leave off.

### Wire numbers when a symbol splits a numbered wire

(PR [#2175](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2175))

With **Automatic disconnection of conductor(s)** on and an automatic wire
numbering active, a fuse, a contact or any other symbol that parts the potential
can be put on a wire that already has a number. That makes two potentials, but
until now both halves kept the old number. The setting **When a symbol put on a
numbered wire splits it** says what happens. It is in *Settings > Configure
QElectroTech > General > Projects* (group **Terminal strips and conductors**), and
it is kept in the application's settings, not in the project. Its entries are in
[Preferences](preferences).

| Entry | The two halves of the wire |
|---|---|
| **Both sides keep the number** (default) | keep the old number, as before |
| **Ask each time** | the question below is asked |
| **The top or left side keeps it** | the top half of a vertical wire, or the left half of a horizontal one, keeps the number; the other half gets a new one |
| **The bottom or right side keeps it** | the other way round |
| **Both sides get new numbers** | each half gets a new number from the numbering |

**The question.** Under *Ask each time* a dialog, **Numbers of a split wire**,
says: *"<symbol>" was put on wire <number> and parts it in two potentials. Which
numbers should the two sides take?* It shows one small picture of the wire for
each answer (**The left side keeps the number** or **The top side keeps the
number**, **The right side keeps the number** or **The bottom side keeps the
number**, **Both sides get new numbers**), with the new numbers in blue and the
other wires of a side following its number. An answer that cannot be done, for
instance because a side has a frozen number, is greyed out; a side with a frozen
number keeps it whatever you answer. When the symbol was put on several wires at
once, the answer goes for all of them. Tick **Remember my choice** and the answer
is stored in the setting above and not asked again; you change it there.
**Cancel** leaves the number on both sides.

![The Numbers of a split wire dialog: Fuse 1p was put on wire W1, three small pictures of the wire for the answers The top side keeps the number, The bottom side keeps the number and Both sides get new numbers, the new numbers in blue, and a Remember my choice box](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-split-wire-numbers.png)
 One undo takes the symbol, the new
numbers and the wires back together.

* **Terminal blocks never change the number.** A terminal block put on a
  numbered wire keeps the number on both sides, whatever the setting.
* **Wires laid in one step.** With automatic numbering on, wires laid in one step
  used to read the counter all before it moved and so got the same number
  (`1.1`, `1.1`, `1.1`, `1.1`). Each now
  gets its own number, and one undo still removes them all.
* Nothing is stored in the project.

See also [Auto-numbering](autonumbering).

---

## 9. Hops where wires cross

Where two wires cross without being connected, a project can draw a small
arc — a **hop** — on one of them, so the crossing cannot be read as a
connection. Until now the only way to show this was to insert a jump symbol
and split the wire around it ([#436](https://github.com/qelectrotech/qelectrotech-source-mirror/issues/436)).

![Left: the default, crossings drawn as plain lines. Right: with hops on horizontal wires, each horizontal wire arcs over the vertical ones it crosses, and the corner where the lower wire turns has no hop.](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-wire-hops.png)

**It is off by default.** Many drawing conventions, the French one among
them, do not use hops; a project that never turns them on is drawn and saved
exactly as before.

### Turning hops on

**Project → Project properties**, page **General**,
the **Conductor crossings** list at the bottom:

![The Conductor crossings list in the project properties, set to Hop on horizontal conductors.](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-wire-hops-setting.png)

| Choice | What is drawn |
|---|---|
| **No hop** — the default | crossings as plain lines |
| **Hop on horizontal conductors** | the horizontal wire arcs **over** the vertical one |
| **Hop on vertical conductors** | the vertical wire arcs **to the right of** the horizontal one |

You choose the orientation rather than "whichever wire was drawn last", so
the whole project looks consistent. The setting belongs to the project: it
is saved in the `.qet` file and every sheet follows it, on any computer.

### Which crossings hop

- Only a real **crossing** hops: one wire passing straight through another.
- A wire that **ends** on another one (a T, usually with a junction dot), or
  **turns** on it, is a connection, not a crossing, and never hops.
- A crossing too close to a bend or to the end of a wire for the arc to fit
  is drawn as a plain crossing.
- Of two crossings closer together than one arc, only the first hops.

### What it changes, and what it does not

- **Drawing only.** No element is added and no wire is split: the wire
  numbers, the wiring list, the parts list and the project database are
  exactly the same with or without hops.
- **Exports:** PDF, SVG, image export and printing all show the hops.
  **DXF export does not** — it writes the wire segments itself and draws
  crossings as plain lines.
- **In the file:** a project with hops on carries
  `<wire_crossings hop="horizontal"/>` (or `"vertical"`). Without that
  element, or with any other value, no hop is drawn — so an older version of
  QElectroTech simply shows plain crossings.

---

## 10. Colour codes (IEC 60757)

The **Conductor color** button on the Diagram toolbar lists the IEC 60757 wire
colour codes, each shown as the code and its name, for example **BU – Blue**.
Picking one does two things at once: it draws the selected wires in that colour,
and it writes the code into the wire's **colour text** (the free-text *Wire
colour* field, stored as `conductor_color`), which the wiring list exports.

| Code | Name | Code | Name |
|---|---|---|---|
| BK | Black | VT | Purple |
| BN | Brown | WH | White |
| GY | Gray | PK | Pink |
| BU | Blue | TQ | Turquoise |
| GNYE | Green-yellow | GD | Gold |
| GN | Green | SR | Silver |
| RD | Red | YE | Yellow |
| OG | Orange | | |

![Four wires between pairs of fuses, drawn brown (BN), blue (BU), green-yellow (GNYE, striped) and black (BK)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-iec-colours.png)

- **Green-yellow (GNYE)** is drawn as green with yellow stripes, the way a
  protective-earth wire looks. It is the only two-colour code.
- The nine colours the button offered before are drawn exactly as they were.
  GNYE, YE, PK, TQ, GD and SR are new.
- **Other color…** and the *Recently used* list change only the drawn colour.
  They do not touch the colour text.
- In the wire properties, a **…** button beside the wire colour field opens the
  same list, and typing in the field suggests codes. Text you type stays as you
  typed it and never changes the drawn colour.
- A wire that is a core of a cable keeps the colour text its cable gives it.

The file format is unchanged: the code goes into the existing `conductor_color`
attribute, which older versions keep as it is.

Added in #1882.

---

## 11. Wire type, and wire data on terminal symbols

### Conductor type

The wire properties have a free-text field **Conductor type** under *Conductor
section*, for the kind of insulation, for example `H05V-K` or `H07V-K`. It
behaves like the colour and section fields: it is kept on copy, paste and undo,
a multi-selection edit shows **Several values** when the wires differ, and it is
written to the file only when it has a value.

It is offered wherever the colour and section are: as **Conductor type** in the
element editor's dynamic text fields, and as the variable `%wt` in the drawing of
the colour-and-section stroke (section 13). Added in #1750.

### A cable core's fields are locked

A wire that is a core of a cable gets its section, colour and conductor type
from the cable. The properties dialog locks the three fields and shows a **❗**
beside each; resting the mouse on it says why. They are cleared when a wire
becomes a core. A wire that belongs to no cable is unchanged.

The locked **Conductor color** field is not left blank: it shows, in grey, the
colour the cable gives that core, taken from the cable field the wire gets
(`-W12:BK` shows `BK`), with its swatch when the colour is a known one. It is
only shown. It is never read back into the wire, so the wire's own colour is
used again once it stops being a core.

![The Conductor color field of a wire that is a core of a cable: locked, with a brown swatch and BN in grey, and a cable field reading WW1:BN](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-core-color-locked.png)

### Drawing the cores of a cable in their core color

(PR [#2173](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2173))

A core of a cable has no colour of its own, but a core in a cable is a colour
(black, blue, green-yellow), and that colour showed nowhere on the wire, which
stayed in its own drawn colour. Tick **Draw the cores of a cable in their core
color** in *Settings > Configure QElectroTech > General > Appearance* (group
**Drawing on the sheet**, see [Preferences](preferences)) and a wire that is a
core of a cable is drawn in the colour its cable gives it.

![The same two wires of a cable with the setting off (left, both drawn black) and on (right, the BN core brown and the BU core blue)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-cores-drawn-off-on.png)

* **Off by default.**
* A core is drawn in its colour when the colour is an IEC 60757 code (`BK`,
  `GNYE`, see section 10) or a DIN 47100 short (`sw`, `gnge`). A core of two
  colours is drawn striped. A core whose colour is not recognised is drawn as
  before.
* Nothing is stored. The setting is in the application's settings, not in the
  project, and unticked every wire is drawn in its own colour again. A
  potential type the project draws from (section 12) still wins over it.

A core also takes nothing from its potential: entering a text on one side of a
pass-through terminal no longer overwrites the cable's own fields on the core on
the other side. This holds for editing a wire's text, for **apply to all** in the
properties dialog, and for properties applied to a whole potential. Added in
#1752.

### Wire data in a terminal symbol's texts

A terminal symbol can show the wires connected to it. In one of its composite
texts, or in a text bound to an information, use these variables:

| Variable | Gives |
|---|---|
| `%{conductor_text}` | the wire number of every wire on the terminal |
| `%{conductor_color}` | the colour of every wire on the terminal |
| `%{conductor_section}` | the section of every wire on the terminal |
| `%{conductor_text_1}`, `%{conductor_color_2}`, ... | the same, for one connection point only, numbered from 1, top to bottom and then left to right |

When wires on the terminal differ, all distinct values are shown, separated by a
space. A terminal with `WAAA` on top and `WBBB` below shows `WAAA` for `_1` and
`WBBB` for `_2`. The text follows the wire when it is connected, removed or
renumbered.

All of them are in the element information list and the composite text dialog,
in the folio and in the symbol editor, as **Wire number**, **Wire color**,
**Wire section** and, per point, for example **Wire number, connection point 1**.
They apply to terminal symbols only. Nothing is stored in the symbol or the
file, so they add no database columns and no parts-list fields.

Added in #1748, #1764.

### Terminal drawn in its wire's colour

*Configure QElectroTech > General > Appearance*, group **Drawing on the sheet**:
**Draw a connected terminal in the color of its conductor**. Off by default,
where every terminal is drawn red. On, a connected terminal takes the colour of
its first conductor and turns red again when the conductor is removed. It
changes only what the editor shows: terminals are not printed or exported either
way. Added in #1719.

A *symbol* can take its wire's colour too: see [Draw this symbol in the color of its conductor](element_editor#symbol-drawn-in-the-colour-of-its-wire) in the element editor. Terminals are not affected by it; this setting stays in charge of them.

---

## 12. Potential types

A **potential type** names a kind of potential (L, N, PE, 24V, 0V) and gives it a
colour, a line style and a width. A project can draw its wires from these types
instead of setting every wire by hand.

### Turning it on

*Project properties > New sheet > Potential types.* The first box chooses how
the project draws its conductors:

| Choice | Effect |
|---|---|
| **Draw conductors from their own style** | The default. Types are not used. |
| **Draw conductors from their potential type, chosen on each conductor** | Pick a type in a wire's properties (**Potential type**). |
| **Draw conductors from their potential type, set on the source terminal** | Set the type on a terminal of a symbol; see below. |

Below the choice is the type list, a table with the columns **Name**, **Colour**,
**Line style** (Solid line, Dashed line, Dots and dashes, Dotted line) and
**Width**. **Add** and **Remove** edit it, and **Restore the default types**
resets it to L, N, PE, 24V and 0V. A section of **Join** buttons lists types
joined on purpose, for example 0V and PE at a power supply: a potential holding
only such a pair is not reported as mixed.

### Colour, section and wire type with the type

A type can also carry the **wire colour**, the **section** and the **wire type** that a conductor is made of, so that choosing a type fills in all three. The extra columns are hidden until you tick **Also give each type a conductor colour, section and type** above the table. The table then has three more columns: **Conductor colour**, **Conductor section** and **Conductor type**.

* **Choosing a type for a wire writes the three values to that wire.** The choice is made in the wire's properties (**Potential type**) or in the **Selection properties** panel: click the wire, then pick the type. A column left empty in the table clears the wire's value.
![The Potential types tab with the box ticked: the table has the extra columns Conductor colour, Conductor section and Conductor type, here filled for L with 1.5 and H07V-K](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-potential-type-columns.png)

* The box is **off by default**. A project saved before this has no such columns, and choosing a type then leaves the wire's own colour, section and wire type alone.
* Nothing is written to wires that already carry a type. Choose the type again on those wires to write the values.
* A core of a cable keeps what its cable says, as everywhere else in the wire data.
* **Configure QElectroTech > New project** has the same **Potential types** tab and table, so a new project starts from your types instead of from the five default ones.
* Project files are unchanged and save as before.

Added in #2003.

### How a type spreads

A type chosen on a wire spreads over the whole potential, as the function does.
Every wire of that potential is then drawn in the type's colour, style and width,
on screen and in every export, and its terminal takes the colour. The wire's own
style is never overwritten: it is used again when the setting is turned off or the
wire has no type. A type does not cross a bridge or a function separation, like
the other wire properties.

### Source terminal mode

In the source terminal mode, the symbol properties get a **Potential sources**
tab (shown only in this mode). Its table lists the symbol's terminals with a
**Potential type** choice for each (**None** by default). A type set on a terminal,
for example the output of a power supply, reaches every wire on that potential
that has no type of its own, through terminal blocks and folio reports. It
stops at other devices: a breaker or contactor pole does not pass it on. A type
chosen on a wire still wins. The other modes keep what you set but ignore it.

The type is saved with the symbol in the project (`.qet`, `.qetz` and `.qetdb`
alike); nothing goes into the symbol's `.elmt` file.

### Checking

*Project > Check potential types...* lists wires of different types joined on one
potential. With types off it says there is nothing to check.

### The `potential_view` query view

The project database has a view **`potential_view`**, one row per potential (the
wires that are electrically one point): its wires, terminals and folios, its wire
numbers, `several_numbers` (1 when it carries more than one number), its
potential type and `names`, the labels of the folio reports on it. It is made
only when a query names it and is never saved. Example, the potentials that carry
two wire numbers:

```sql
SELECT potential_key, wire_numbers FROM potential_view WHERE several_numbers = 1;
```

See **[The project database](project_database)** for how to run a query.

Limits: a type is not exposed to scripts, and renaming or removing a type leaves
wires that used it drawn in their own style.

Added in #1746, #1772, #1804.

---

## 13. Numbering wires per plant

A project laid out by installation often numbers the wires of each plant (`=`)
from the start. A conductor numbering part can count per plant.

- **Counter.** In the numbering rule editor (*Project properties > Auto
  Numbering*), a part of a conductor numbering can be set to **number format 1 -
  Plant**. It counts each plant on its own: a new wire on a folio of `=SILO`
  continues the count of `=SILO`, whichever folio it is on. It is offered for
  conductor numberings only. The rule's start and step are used. The project
  saves a `<conductor_plant_counters>` element only once such a counter has
  numbered a wire.
- **Renumber conductors.** The numbering management dialog has a **Renumber
  conductors…** button beside **Renumber element(s)…**. It asks for a **Numbering**
  and the **Sheets** (all by default), shows what will change, and applies it as
  one undo step. It gives one number per potential, in sheet order and from the
  top left of each sheet. A potential with a frozen conductor, or one reaching a
  sheet you did not choose, keeps its number. Plant counters are renumbered too.
  Nothing changes unless you press the button.
- **Duplicate check.** *Project > Find duplicate signals and components...* has a
  checkbox **A wire number is unique within its plant (=)**. Ticked, a wire takes
  the plant of its sheet and is reported only against wires of that plant, and
  the report names the plant (for example "101 in =SILO"). Off by default, where a
  wire number is unique across the whole project. The choice is remembered, and it is also a check option in the project
  properties.

Added in #1809, #1815, #1810.

---

## 14. The stroke with colour and section

A wire can show a **Stroke with colour and section** (wire properties, Multiline
tab): a slanted stroke across the wire with the colour above and the section below.
**From the start** places it along the wire, and **The stroke replaces the
conductor's text** hides the wire's own text.

**Customize...**, beside the position, opens an editor, **Customize the stroke
and its texts**, with a live preview. Tick **Use a customized drawing** to use
your own drawing instead of the slanted stroke. The drawing is saved with the
project, so it looks the same wherever the project is opened. **Back to the
standard drawing** returns to the default.

| Part | What you set |
|---|---|
| **Shape** (Line, Circle, Rectangle) | Position X and Y, Rotation, Length, Height, Pen width (or the conductor's), Colour (or the conductor's own), Filled |
| **Text** | the formula text, Position X and Y, Rotation, Size (or the conductor's), Alignment (Left, Center, Right and Top, Middle, Bottom), Colour, **Text stays horizontal** |

Shapes and texts are added, removed and dragged in the preview. A text is a
formula using the wire's variables, listed under **Insert a variable**:

| Variable | Gives |
|---|---|
| `%wc` | the wire's colour |
| `%ws` | its section |
| `%wf` | its function |
| `%wv` | its voltage / protocol |
| `%wt` | its conductor type |
| `%wb` | its cable |

**On a vertical conductor** turns the whole drawing by 90, 180 or 270 degrees
where the wire runs up and down (**As designed** keeps it). **Text stays
horizontal**, off by default, keeps one text upright while the others turn.
**Use for new projects** makes this the drawing projects created from now on
start with. A project that customised nothing draws the stroke as before. The
editor is one undo step.

Added in #1955.

---

## 15. Junctions

A junction is a place where wires meet: a corner, a T, a crossing. Symbols made as
terminals stop the wire there, so a wiring list or a cable list ends at the
junction itself. A symbol of the **Junction** element type is different: it is a
connection point on a wire, and the wire is followed through it. It takes no
number, does not appear in the terminal block manager and never appears in the
parts list.

The chain is set once in the **element editor**, in the element properties with
type **Junction**. A table lists the symbol's connections, and each gets a role:
**Not assigned**, **Source**, **Target 1**, **Target 2** or **Target 3**. The Source is
the connection the wire comes in at, and the targets are the ones it goes on to.
It is stored in the symbol, so every copy of it behaves the same.

| Where | What changes |
|---|---|
| Cable list | A cable lands where the chain leads, not at the junction |
| Wiring list (CSV export, **Wiring list (database)**, `--export-wiring`) | The halves that stopped at a junction are written as the one run they are |
| Terminal strip | The stub above the strip says what its wire comes from and where it goes on |

A junction with no Source is never guessed: its rows stay as they are, and the
wiring list dialog says how many such junctions there are. Existing symbols and
projects are not affected.

Added in #1844.

### The angled T-junctions: Thru left and Thru right (IEC 61082-1, 7.1.3.1)

IEC 61082-1 (clause 7.1.3.1, figures 29 and 32) draws a T-joint with a 45°
stroke to show where the wires really meet. The slanted wire is the feed. The
device on the branch takes both wires: the feed lands there and leaves again
for the other side. The *Connections* toolbar's **T-junction** and
**T-junction, mirrored** place these symbols. They are **Thru left** and
**Thru right** in the collection, under *Electric › All-pole › Connections*.

These two symbols are **Junction** symbols with this chain:

| Symbol | Source (the slanted side) | Target 1 | Target 2 | Wiring list |
|---|---|---|---|---|
| **Thru left** | left (terminal 1) | branch (terminal 3) | right (terminal 2) | left → branch, branch → right |
| **Thru right** | right (terminal 2) | branch (terminal 3) | left (terminal 1) | right → branch, branch → left |

Before this change they were plain terminals, so each of the three wires ended
at the T. With a device L on the left, R on the right and B on the branch of a
Thru left, **Project → Wiring list (database)** gave three rows that end at the T:

![Wiring list before: three rows, L, B and R each ending at terminals 1, 3 and 2 of the T](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-thru-before.png)

Now it gives the two runs that are really wired, L to B and B to R:

![Wiring list after: two rows, L to B and B to R](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-thru-after.png)

The cable list and the terminal strip follow the same chain (see the table
above). **Splice** in the same folder stays a terminal: it is a real part,
a crimp splice, with its own label, and it belongs in the parts list.

Limits:

* A project keeps the copy of a symbol saved in it. A project that already has
  Thru left or Thru right keeps the old terminal copy, and goes on placing that
  copy, until you run **Update elements from the collections** (see
  [Symbols already on the sheet](placed_symbols) §4).
* After that update, the copies already on the sheet act as junctions only once
  the project is closed and opened again.
* *T-junction, double wire at the branch, from the left* / *from the right*
  have no built-in symbol, so they place the one highlighted in the collection,
  and their chain is whatever that symbol says.

> Checked on 2026-12-27: PR #2279 is merged, so its notice is gone. Nothing else on the page re-checked.
> Checked against build `5e424a6f0` on 2026-12-25 (upstream master; *Drawing the shield of a cable*, by hand: a shield over the wires of one cable, one over none, the two rows and the undo step. Read from source: Ctrl, right-click, several cables, automatic wiring and the terminal strip). Nothing else re-checked.
> Checked against build `5e424a6f0` on 2026-12-25 (upstream master; by hand: the part fields in the cable window, in the order of the table, and **Group by article number** in *Export to CSV*, which can be ticked once identical parts are grouped; ctest `tst_cablelist`, `tst_cabletypepick`, `tst_cablecoreroles` and `tst_groupedbom`, which cover the lists, the counting and picking a type, run on the same files). Nothing else on the page re-checked.
> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; by hand: the **Cores** table of a cable with five cores, a spare ticked and a wire given to another core, both found in the saved file. The saved path of automatic wires, the cross-section, cores by colour and leaving out the core names read from source). The sections about open pull requests: tried on builds of those branches, which is where their pictures come from.
> Earlier: checked against build `7e82f9b88` on 2026-12-19 (§18, Keep wire texts off other wires: the `grafcet.qet` and `2612_ats_singlephase.qet` examples exported to SVG with the project property off and on and compared, which is where the two pictures come from; the obstacles, the 0.75 mm / 1.5 px gap, the fall-back when no clear place exists and the cases that place the text again read from `conductor.cpp` and `qetproject.cpp`; the box's label read from `projectconfigpages.cpp`). Earlier: checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand in the program: the **…** menu of a cable type's **New entry** form (two colours picked, the menu staying open), a cable drawn across two wires, the **Draw the cores of a cable in their core color** box ticked in *Configure QElectroTech > General > Appearance* (before and after on the same folio), the locked **Conductor color** field of a core, and the **Numbers of a split wire** question when a fuse was dropped on a numbered wire with the setting on *Ask each time*. Read from source, not run: the other four entries of the setting, **Remember my choice**, the frozen-number note, the DIN 47100 shorts and striped two-colour cores, and the wires laid in one step.
> Earlier: checked against build `98d04e2a9` on 2026-12-14 (upstream master, build-fast of that tree; section 19: by hand on a demo project of three sheets, the menu path, the dialog, **Number wires now** and the end text tick box were used and their labels and defaults read from source; the rule for the reserve and the stored property names read from source). Section 17, cable types (#2113, #2115): by hand on that build, the **Cable** window opened after drawing a cable line across two wires, **Edit entry** filled in with a manufacturer and an order number and saved, the two new columns seen in the list; the labels read from `cablecreatedialog.cpp` and `cabletypelist.cpp`; the remembered layout read from source, not tried across a restart. Earlier: checked against build `1f5c455c0` on 2026-12-08 (section 18: by hand on that build: IEC chosen in the project properties, the Conductor page of New sheet showing Vertical left and Horizontal at the top, Move the texts of the existing wires there too ticked on `affuteuse_250h.qet` and undone in one step; Keep wire texts off other wires by PDF export of `industrial.qet` with and without it; ctest `tst_wiretextside`, `tst_wiretextexisting`, `tst_wiretextclear`, full suite 380/380). Earlier: checked against build `7d5728e20` on 2026-12-05 (by hand: the **Block global overwrite** box was found, ticked and shown in the conductor properties dialog on that build; what a blocked wire is skipped by, the dash in the panel and the list of what still overwrites are taken from the program source). Earlier sections: checked against build `3a06a1c6d` on 2026-12-01.

> Checked against build `8074bcd22` on 2026-12-08 (by hand: Thru left and Thru right with devices on all three connections, **Project → Wiring list (database)**, before and after; ctest `tst_thrujunctions`).

---

## 16. Drawing fixes

- **A wire dropped on a terminal that already has a wire** is made. It used to be
  refused without a word, because the end of the existing wire was drawn over
  the terminal. The first terminal under the pointer is used now (#1853).
- **A double-click on the middle of a wire opens its properties.** The first
  click selects the wire and puts a handle under the pointer; a quick second click
  on the same spot now opens the dialog instead of starting a drag. Dragging a
  handle is unchanged (#1854).
- **A wire between two terminals on the same point is not drawn.** Two symbols
  placed against each other, such as a corner beside a T-junction, can be joined
  by a wire with no length. It still connects them (potential, numbering, wiring
  list) but is not painted and does not catch clicks, so the upper of two stacked
  junctions can be clicked. It is left out of the DXF export (#1728).
- **A new wire across a function separation** takes the voltage / protocol and the
  drawing (colour, secondary colour, line style, dash pattern, line size and
  width) from the other side of the terminal, as if there were no separation. The
  wire's own text, number and function stay on their own side, and what the
  wire's own side already says wins. A bridge passes only the voltage / protocol.
  Projects that use no function separation are unaffected (#1959).

---

## 17. Cables

> This section replaces the note in section 5 that QElectroTech has no cable
> object: it now has one. Section 5 still describes the **Cable** field of a
> conductor.

A cable groups wires as its cores. This page covers what was added to cables;
the rest is on the cable's own properties panel and in the cable list.

### Part fields and comment

A cable's properties have the part fields of a symbol, with the same names, and a
**Comment**. They are not drawn on the sheet.

| Field | In the file | In `qet_cables` |
|---|---|---|
| **Article number** | `article_number` (a symbol uses `designation`, which is the name of a cable) | `article_number` |
| **Manufacturer** | `manufacturer` | `manufacturer` |
| **Order number** (called *Part number* before [PR #2295](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2295)) | `manufacturer_reference` | `article` |
| **Internal number** | `machine_manufacturer_reference` | `internal_number` |
| **Supplier** | `supplier` | `supplier` |
| **Comment** | `comment` | `comment` |

- The grouped parts list counts each cable that has an order number, one row per
  part, as it does for a symbol. With **Group by article number** in *Export to
  CSV* ([PR #2297](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2297))
  it counts by article number instead.
- The cable list offers all of them as optional columns, off by default.
- In *Project > Reports...* the **Cable list** report gets a **Comment** column,
  shown only once some cable has a comment.
- They are saved on `<cable>` only when set, so existing projects save as before.

### Cross-section of the cores

**Cross-section** in the cable's properties, for example `1.5 mm²`, is the
section of each core. Every wire that is a core of the cable shows it as its own
section, on the drawing and in the lists. The check *Wires too thin for their
protection* uses it too.

* **The cable owns it.** The section of a core is changed on the cable; Search &
  Replace and scripts leave it alone on the wire.
* **A wire's own section comes back** when it leaves the cable, or when the
  field of the cable is emptied.
* **From the cable type file:** a new cable, or one whose type is changed, takes
  the value of the file's `section` column. It is empty when the file gives
  none.
* The cable list has a **Cross-section** column, off by default.
* A section written like `3G1,5` is read as 1.5 mm² by the thin-wire check and
  the panel wiring, not as 3.
* One value counts for all cores. A cable whose cores have different sections
  cannot be described yet.

Added in PR [#2253](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2253).

### Cores by colour, the core table and spares

Drawing a cable gives its cores to the wires it crosses in the order of the
cable type. A 5G2,5 drawn across L1, L2, L3 and PE then puts the grey core on PE
and leaves green-yellow free. Tick **Give cable cores to wires by color and
role** (*Configure QElectroTech > General > Appearance*, group **Drawing on the
sheet**, off by default), and:

* a PE wire takes the green-yellow core, and an N wire the blue one;
* a wire with a colour of its own takes the core of that colour;
* the other wires take the other cores in the order of the cable.

What a wire is comes from its colour, its potential type, its function or a text
such as `PE` or `N`. Cables drawn from a script keep the order of the cable.

**The core table.** The properties window of a cable has a **Cores** table with
the columns **Core**, **Color**, **Wire** and **Spare**.

![The Cores table in the properties of a cable: five cores with their colors, a list to choose the wire of each, and the blue core ticked as a spare](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-core-table.png)

* **Wire**: choose the wire of a core from the list. The core that was on that
  wire takes this core's place.
* **Spare**: tick a free core to mark it as a spare. It is listed as a spare in
  the lists of cores, and drawing a cable uses it only when no other core is
  left.

The check **Cable core colors** finds a PE wire on another core than the
green-yellow one, and the reverse. See
[Checks](project_languages_and_checks#4-the-check-panel).

Added in PR [#2229](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2229).

### Leaving the core names off the drawing

A cable drawn as one line writes the name of each core beside its slash. Untick
**Core colors** in the *Drawing* column of the cable's properties, and that
cable is drawn without them. The slashes and the wiring stay. Format Painter
copies the setting, and a script reads and sets it as `show_core_names`.

It is ticked by default, so existing cables look as they did. An older version
shows the names again, and drops the setting when it saves.

Added in PR [#2265](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2265).

### Filled from the cable type file

When you pick a cable from the cable type file, or change a cable's type, the
part fields above are taken from the file (columns `manufacturer`,
`manufacturer_reference`, `machine_manufacturer_reference` and `supplier`; the
article number is the `designation` of the material file), in the same undo step.
They are taken as one set: another type also replaces a number typed by hand. A
line without a maker and without any of the numbers, or picking the same line
again, keeps what the cable has.

The cable types can also be kept in the materials list instead of a file of
their own: see [Symbols and parts](symbols_and_parts#cable-types-in-the-same-file).

### Manufacturer and order number when editing cable types

(PR [#2113](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2113))

The **Cable** window that opens when you draw a cable line (*Edit > Add > Draw a
cable*), or when you change a cable's type, lists the cable types in its **New
cable** tab. **New entry** adds a type to the cable type file and **Edit entry**
rewrites the selected one. Both open the same form, now with five fields:

![The Edit entry form of a cable type: Designation LIYCY 2x0,75, Number of cores 2, Core colors br,wh, Manufacturer Example Cables Ltd and Order number EC-2075](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-cable-type-edit-entry.png)

| Field | Column of the file | Notes |
|---|---|---|
| **Designation** | `designation` | the name of the type |
| **Number of cores** | `cores` | 0 (shown as a dash) means the file does not say |
| **Core colors** | `core_colors` | one colour per core, separated by commas, in the order of the cores |
| **Manufacturer** | `manufacturer` | new |
| **Order number** | `manufacturer_reference` | new. |

Fields left empty stay empty in the file. **Save** writes the file, **Cancel**
leaves it exactly as it was. The new columns show in the list of types:

![The New cable tab of the Cable window: three cable types, the first with the manufacturer Example Cables Ltd and the order number EC-2075 in two extra columns](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-cable-type-window.png)

* **A cable taken from that type copies the two values** (see the section above),
  and they then belong to that cable: editing one cable's manufacturer or order
  number leaves the type file and the other cables alone.
* **An older type file** has only the three columns. Saving an entry that has a
  manufacturer or an order number **adds the missing columns** to the file; an
  entry with neither leaves the file's columns as they are. Columns you added
  yourself, and the cells in them, are kept, and so is the file's separator.
* The file is the one chosen in *Configure QElectroTech > General*, **Cable type
  list file** (see [Preferences](preferences)); the form writes to it directly.

### Picking the core colors

(PR [#2172](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2172))

Beside the **Core colors** field of **New entry** and **Edit entry** is a **…**
button (hover text: *Add the colors of the cores, in the order of the cores*). It
opens the same IEC 60757 colours as the wire colour menu (section 10), each with
its swatch.

![The New entry form of a cable type with Core colors BN,BU and the menu of the ... button open: the IEC 60757 colors with their swatches, then Remove the last color and Clear](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-core-colors-menu.png)

* Each click adds **one core** at the end of the field, after a comma, and the
  menu stays open for the next, so the order of your clicks is the order of the
  cores. A colour may come twice.
* **Remove the last color** takes the last core off again (this also stays
  open). **Clear** empties the field and closes the menu.
* The field is still free text: what you type, for instance `br,sw,gr`, is kept
  as typed, and so is a field you never touch the button for. The placeholder
  shows the IEC form, `BN,BK,GY,BU,GNYE`, which is what the menu writes.
* Nothing new is stored: the cable type file has the same `core_colors` column as
  before, so it opens in older versions.

### The cable window remembers its layout

(PR [#2115](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2115))

A column widened in the list of types, for example to read the core colours,
was back at its default width the next time, and the window at its default size.
Both now come back the way you left them, also after a restart, and so does the
**order the list was sorted in**.

* It is remembered when the window closes, whether by **OK**, **Cancel** or the
  close button, and used the next time it opens. There is nothing to switch on.
* The column layout is kept **only for a type file with the same number of
  columns**: a layout saved for five columns says nothing about where the
  columns of a ten column file stand, so it is left out then.
* The window never opens bigger than the screen it opens on.
* Only this list: the columns of the **Existing cables** tab are not remembered,
  and nothing changes in drawings or project files. The layout is kept in the
  settings file under `cable-management/cable-type-list-header`,
  `cable-type-list-width` and `cable-type-list-height`.

### Drawing the shield of a cable

Choose *Edit → Add → Draw a shield*. A shield is a dash-dot ring around the
cable, with a line to a connection point that is wired like a symbol.

1. Click where the connection point goes (Ctrl places it off the grid).
2. Move over the cable and click again. The first grid step is the line, the
   ring begins after it. It is always straight, along the direction you moved
   furthest. Right-click cancels.

![A cable W1 with three wires; below its line a flat dash-dot ring surrounds the wires, and a short line leads from the ring to a connection point on the right](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/cable-shield-drawn.png)

The ring belongs to the cable of the wires it surrounds:

| Under the ring | What happens |
|---|---|
| wires of one cable | the shield is that cable's |
| wires of several cables | you are asked to choose one: a shield belongs to one cable |
| no cable | you are asked whether to draw it anyway, for an internal connection. **No** is the default |

- Ring and connection point are one group: they are selected, moved, turned,
  copied and deleted together, and drawing them is one undo step.
- With automatic wiring on, the connection point is wired to a free terminal in
  line with it, as a symbol is.
- With the shield selected, the *Selection properties* panel has two rows:
  **Connection point faces** (**Up**, **Right**, **Down** or **Left**) and
  **Shield of**, the name of the cable.
- **In a terminal strip:** a terminal the shield is wired to is marked as
  **Shield** by itself, and the plan draws the ring around the cable there. When
  the shield ends nowhere on the strip, the ring has the protective-earth symbol.
  See [A shield linked to a cable](terminal_strips#a-shield-linked-to-a-cable).

Added in [#2243](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2243).

### Cable text fonts

*Configure QElectroTech > General > texts*, group **Cable texts**, has one row for
each text of a cable: **Designation**, **Type**, **Plant (=)**, **Location (+)**,
**Length** and **Core colors (all of them)**. Each has a font button and a reset
button beside it. Texts left alone keep following the font the drawing writes its
own texts with, a shade smaller. The single font older versions stored still
reaches every text that has no font of its own. A cable given a font of its own
keeps it. The button that set all five at once is gone.

### Two fixes

- **Copying a cable keeps its cores.** Pasting a sheet with a cable no longer
  takes the cores away from the original cable (#1834).
- **A cable ends at its terminal strip.** In the cable list a cable from strip
  `-X1` to motor `-M1` used to start at `-X1:1` and end at `-X1:2`, because each
  terminal counted as a separate end. All the terminals of one strip now count as
  one end, named after the strip, so the cable reads `-X1` to `M1`. A terminal not
  yet in a strip belongs to the strip its label names (`X1:2` is in `X1`) (#1826).

Added in #1940, #2004, #1894, #1834, #1826, #2113, #2115.

From a [script](scripting#cables): read and edit a cable's manufacturer, part
number and text settings, and draw further sections of a cable (#2112).

---

## 18. Where the wire text goes (IEC 61082-1, 7.1.3.5)

IEC 61082-1 (clause 7.1.3.5) asks that a text on a connecting line does not
touch or cross a line, and that it stands **above** a horizontal line and **to
the left** of a vertical one. QElectroTech puts a wire's text in the middle of
its longest straight stretch, **below** a horizontal wire and **to the right**
of a vertical one, whatever other wire crosses there. Each wire keeps its own
side in its properties, under *Position and rotation of the conductor text*
(**Horizontal at the top** / **Horizontal down**, **Vertical left** /
**Vertical right**). A text you moved by hand stays where you put it.

Three settings, all off until you choose them, bring the placement to IEC.
They build on [the project's drawing standard](revisions_and_documents).

### IEC side for new wires

Choosing **IEC** under *Project properties → General → Drawing standard:*
also sets *Position and rotation of the conductor text* to **Vertical left** and
**Horizontal at the top**:

- on the *New sheet → Conductor* page, the defaults new sheets start with, as
  soon as IEC is chosen;
- in each existing sheet's own defaults, when you press **OK**. A wire drawn on
  a sheet takes that sheet's defaults, so this is what new wires get.

Only a side still at the old default (below, right) changes; a side you chose
is kept. Choosing **As before** or **NFPA** again puts back below and right
where a side is still on the IEC one. Opening the dialog and pressing **OK**
without choosing in the list changes nothing. Wires already drawn keep their
side: see the next section.

![The New sheet, Conductor page after choosing IEC: Vertical left and Horizontal at the top](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-text-side-iec-defaults.png)

### Moving the texts of existing wires

Under the drawing standard, **Move the texts of the existing wires there too**
is enabled when IEC is chosen. Ticked, **OK** puts the text of every wire of
the project that is still below or to the right above or to the left. It is
one step on the undo stack, *Move the texts of N wire(s) to the IEC side*, so
**Edit → Undo** puts them all back.

- A side you chose, and a text you moved by hand, stay as they are.
- The box is an action, not a setting: it is not saved, and it is unticked
  the next time the dialog opens.
- A text moved above or to the left can land on a text of a symbol, as the
  small 50 below does on the reference under `dcy`. Only other wires are
  avoided ([next section](#keep-wire-texts-off-other-wires)); move such a text
  by hand.

![Project properties, General: Drawing standard IEC, with Move the texts of the existing wires there too ticked](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-text-side-dialog.png)

Sheet 5 of the example `affuteuse_250h.qet`, before and after. The small wire
numbers (15, 16, 17, 19, 50, 35) went above or to the left. The large 15, 21,
22, 23 are terminal labels, not wire texts, and stay. The cross references read
`/.C2` because IEC was chosen (see
[IEC cross references](revisions_and_documents)).

![Sheet 5 of affuteuse_250h.qet before: wire numbers below and to the right of their wires](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-text-side-before.png)

![Sheet 5 of affuteuse_250h.qet after: the wire numbers QElectroTech placed are above and to the left](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-text-side-after.png)

### Keep wire texts off other wires

*Project properties → General* has **Keep wire texts off other wires**, off by
default. Ticked, a wire text that QElectroTech placed slides along its own
straight stretch, 5 px at a time on either side, to the nearest place where it
is clear of:

- a wire of another potential,
- the drawing of a symbol (a wire corner is not a symbol),
- a text shown on a symbol, such as its label or its terminal markings.

"Clear" means 0.75 mm of free space all round the written part of the text
(IEC 61082-1, 7.1.3.5): 0.75 mm at the project's drawing scale when the project
is drawn to scale (see [Drawing to scale](drawing_to_scale)), and 1.5 px (the 2 px
per mm of a project in pixels) when it is not. With the box unticked none of
this applies and nothing changes.

- **No clear place.** When no place along the stretch is clear of wires,
  symbols and symbol texts together, the text takes the nearest place that is
  clear of the other wires only. It may then touch a symbol, but it is never
  left across a wire. Only when no place is clear of wires either does the text
  stay where it was.
- Wires of the text's own potential, which carry the same number, are not in
  the way.
- Other wire numbers and free texts are not obstacles either, only wires and
  symbols are.
- A text moved by hand stays where you put it.
- Drawing or moving a wire across a text slides that text off it too.
- A symbol dropped or moved onto an existing wire text does not move the text.
  The text is placed again when its wire is placed again: a new path, a new
  text, the box ticked, a new drawing scale or module (the gap is in mm, so it
  changes with them) or opening the project.
- It is stored as the project property `wire_texts_clear` (`true`) only when
  ticked, so a project without it opens, saves and looks as before. Ticking or
  unticking it places the texts of the open sheets again. It is a setting of
  the project, not an edit, so it is not on the undo stack; untick it to go
  back.

Sheet 20 of the example `industrial.qet`: the text **0VDC** stood over the
vertical 24V2 wire (top); with the box ticked it moves left, clear of it
(bottom):

![industrial.qet sheet 20, box off: the text 0VDC is crossed by a vertical wire](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-text-clear-off.png)

![industrial.qet sheet 20, box on: 0VDC moved left of the vertical wire](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-text-clear-on.png)

Sheet 1 of the example `grafcet.qet`, exported as SVG with the box off, then
on: the two short wire texts beside the transition **T 02** touched the
transition's bar and the step below it; ticked, they stand 5 px further out,
clear of both:

![grafcet.qet sheet 1, box off: the wire texts touch the transition bar and the step box](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-text-symbol-off.png)

![grafcet.qet sheet 1, box on: the wire texts stand clear of the transition and the step](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-text-symbol-on.png)

The [Texts on wires check](drawing_to_scale) still reports a text over a wire,
for instance one moved by hand.

Added in #2116, #2117, #2118; symbols and the 0.75 mm gap in #2205.

---

## 19. Wire numbers by a pattern

The numbering of §13 and [Auto-numbering](autonumbering) builds a wire number from
counters and parts. **Project → Wire numbers by pattern...** is a shorter way
for projects that number wires the way many drawing sets do: write the number
as a pattern, such as `{page}.{n:2}`, which gives `200.01`, `200.02`... on sheet
200. Nothing changes for a project that never opens the dialog: the settings
are stored only once they differ from the defaults.

![The Wire numbers by pattern dialog: the pattern {page}.{n:2}, a counter that starts again on each folio, and a preview listing six wires without a number and the numbers 1.01, 1.02, 2.01, 2.02, 3.01 and 3.02 they would get](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-wire-number-pattern.png)

### The pattern

A pattern is free text with fields in braces. It needs the counter `{n}`; any
other text is written as typed.

| Field | Written as |
|---|---|
| `{page}` | the sheet's number: its title block **Sheet** field up to a `/`, so `%id/%total` gives `1`, not `1/3`. A sheet with no number gives its position |
| `{column}` | the column number where the wire starts (empty for a wire starting outside the border) |
| `{row}` | the row letter where the wire starts (without I and O under IEC, see [Revisions, document kinds and drawing standard](revisions_and_documents)) |
| `{location}` | the sheet's location (`+`), without the `+` |
| `{plant}` | the sheet's plant (`=`), without the `=` |
| `{n}` | the counter |
| `{n:3}` | the counter with at least three digits (`001`); nine digits at most |
| `{n:A}`, `{n:a}` | the counter in letters: `A`, `B` ... `Z`, `AA`; `a`... in lower case |

A wire *starts* at its left end for a numbering by columns and at its upper end
for one by rows. The dialog says what is wrong when a pattern has an unknown field
(*Unknown field {x}*), no counter (*The pattern needs the counter {n}*) or a
counter wider than nine digits; nothing is saved or numbered until it is right.

### The dialog

| Field | Meaning |
|---|---|
| **New wires take their number from the pattern** | off by default. Ticked, a wire you draw is numbered by the pattern instead of the conductor numbering chosen for the sheet (see below) |
| **Pattern:** | default `{page}.{n:2}` |
| **Counter:** | **Starts again on each folio** (default), **Starts again in each location (+)**, or **One counter for the project** |
| **Reserve per folio:** | numbers left free after each sheet, for wires drawn there later, so the next sheets keep their numbers. It only matters for a counter that goes on over several sheets (location or project) |
| **Order on the folio:** | **By columns (left to right)** (default) or **By rows (top down)** |
| **Numbering:** | **Fixed: numbers stay, new wires take the first free one** (default) or **Recalculate: number every wire anew, in order** |
| **First number:** | where a counter starts, default 1 |

Below the fields a **Now / New** list previews what **Number wires now** would
change, one line per potential (**(none)** where the wire has no number yet), or
says **Every wire already has its number**. The buttons:

- **Number wires now** keeps the settings and numbers the wires of the whole
  project at once, as one undo step (*Number wires by pattern*). It is greyed
  out while the pattern is wrong or the project is read-only.
- **OK** keeps the settings and closes the dialog; **Cancel** keeps nothing.

### Fixed and recalculate

Wires joined through terminals, junctions and folio reports are one potential
and carry **one number**.

- **Fixed** keeps every number a wire has. A wire without one gets the first
  number of its sheet that no other wire uses.
- **Recalculate** numbers every wire anew, in the order chosen. It keeps what the
  pattern could not have written: a text typed by hand (`PE`, `N`, `L1`, `+24V`),
  a number below **First number**, and any wire with **Freeze label**.
- A pattern made only of fields, such as `{n:A}`, cannot tell its numbers from
  names typed by hand (`PE` is also a counter value). With **Recalculate** the
  dialog then says so; freeze the wires you want to keep.

### New wires

With **New wires take their number from the pattern** ticked, a new wire takes
the first free number of its sheet, in both modes, inside the undo step that adds
the wire. No other wire changes. Only its sheet is read (and, for a counter over a
location or the project, the sheets before it).

### Where it is stored

Seven project properties, written only when the settings are not the defaults:
`wire_number_pattern`, and the same name with `_active`, `_scope` (`folio`,
`location`, `project`), `_reserve`, `_order` (`columns`, `rows`), `_mode`
(`fixed`, `recalculate`) and `_start`. The project properties table does not
list them, and saving it keeps them.

### Examples

| Pattern | Counter | Gives |
|---|---|---|
| `{page}.{n:2}` | each folio | `1.01`, `1.02`... then `2.01`... |
| `{page}-{n:A}` | each folio | `3-A`, `3-B`... |
| `W{n:3}` | project | `W001`, `W002`... across all sheets |
| `{plant}{location}.{n}` | each location | counts again in each location |

Added in #2079.

### Text at each end of the wire

The number sits once on a wire. To read it where the wire lands on a terminal,
open the conductor properties (double-click a wire) and tick **Text at each end of
the conductor** on the Multiline tab, under *The stroke replaces the conductor's
text*. Its tooltip: *The conductor's text is also written at each end of the
conductor, along its direction.*

![The Multiline tab of the conductor properties, with the box Text at each end of the conductor ticked](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-wire-end-text-option.png)

![A wire numbered 1.02 with its number written again at both ends, along the wire](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/conductors-wire-end-text.png)

- Off by default, and a wire's own setting: it is saved as `end_labels="1"`, only
  when set, so other projects save as before. **Apply properties to all conductors
  of this potential** applies as for the other options.
- It needs a multiline wire with a number; the placeholder `_` is not written.
- The text runs along the wire just above it, with the wire's font and colour,
  never upside down; on a vertical wire it reads from bottom to top.
- It is shown and hidden with the wire numbers (*Display → Display → Conductor texts*).

Added in #2079.

---

## See also

- **[User manual](user_manual)** — the walkthrough for drawing wires
- **[Wires per terminal](wires_per_terminal)** — an optional limit on wires per terminal ([PR #1272](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1272))
- **[Auto-numbering](autonumbering)** — how wire numbers are generated and frozen; §19 here numbers them by a pattern
- **[Linking wires across pages](folio_links)** — sheet reports
- **[Terminal strips](terminal_strips)** — where conductors land on real terminals
- **[Connectors](connectors)** — plugs and sockets with their pins
- **[Device types](device_types)** — what a device is made of
- **[Plants and locations](plants_and_locations)** — the plant (=) used by per-plant numbering
- **[Search & Replace](search_and_replace)** — changing many conductors at once
- **[Showing and hiding kinds of items](showing_and_hiding_items)** — hiding
  every wire number for a while (*Display ▸ Display ▸ Conductor texts*)
- **[CLI reference](cli_reference)** — the export commands above
- **[Mouse modifiers](mouse_modifiers)** — Ctrl while dragging, and the rest

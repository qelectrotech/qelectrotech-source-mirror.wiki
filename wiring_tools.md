# Wiring tools: automatic connections, the Connections toolbar and chained reports

Tools that draw or maintain wires for you. Terminal strips, bridges and
terminal labels are on [Terminal strips](terminal_strips).

| Tool | Section |
|---|---|
| A project in which terminals in line connect by themselves | [1](#1-projects-with-automatic-connections) |
| Corners, T-junctions, interruption points and cross-references in one click | [2](#2-the-connections-toolbar) |
| Folio reports chained over three or more folios | [3](#3-chained-folio-reports) |
| A cable drawn across wires, from a script | [4](#4-a-cable-across-wires-from-a-script) |

---

## 1. Projects with automatic connections

*File → New project with automatic connections* creates a second kind of
project. Its kind is chosen once, when it is created; *Automatic connections
(chosen when the project is created)* then only shows, ticked and greyed out,
that the project is of this kind.

In such a project:

* **Terminals in line connect to the next free terminal they face**, with a
  wire, and are disconnected again when you move them out of line. Wires made
  this way follow when symbols move.
* *Connect aligned terminals on this folio* connects every free terminal of the
  folio to the next free terminal it faces, once, on demand. It has a shortcut
  entry (*Diagram editors*) with no key assigned by default.

An ordinary project is unchanged. In an ordinary project the wires you draw
yourself stay yours.

### How the automatic wires behave

* **They cannot be selected.** With live automatic connections the wires are laid
  by QElectroTech, not by you. A click on one, or a selection rectangle drawn
  right to left across some corners, no longer picks the wires; the symbols at
  their ends are selected as before. A wire that is no longer automatic can be
  selected again. (#1791)
* **You cannot draw a wire by hand on a terminal** while the project keeps its
  automatic connections up to date. A wire cannot be started on a terminal, and
  one dragged onto a terminal is refused (the terminal shows red). That would mix
  both ways of wiring on one sheet. To draw a wire by hand, switch the automatic
  connections off for a moment. (#1791)
* **A wire ends at the nearest terminal facing it.** A corner put on an automatic
  wire, with its terminal on the line and facing one end, no longer lets the wire
  run on through it to the symbol beyond. The wire is made anew to that terminal.
  The search for a partner stops at the nearest terminal facing it, free or not,
  and does not run past a terminal facing the other end. A terminal turned across
  the line, beside it on its edge, still leaves it free. (#1829)
* **A wire out of line is hidden while you drag.** While a symbol is dragged, its
  automatic wires used to follow it, grey and bent. They are removed at the drop
  if their ends no longer face each other in line, so such a wire is now hidden
  until the drop. One whose ends are still in line stays shown. (#1829)
* **Only a symbol's frame stops a wire.** A symbol stopped a wire over the
  bounding rectangle of its drawing, which is one pixel of line width larger than
  its frame. A T-junction's line ends on its terminals, so its top terminal
  reached one grid step up and stopped a wire passing there, and the neighbour
  one step below got no wire. The body that stops a wire is now the frame given by
  the symbol's definition (width, height and hotspot), mapped to the sheet.
  (#1865)
* **Drawing aids stop wires too, even when hidden.** An interruption point is a
  [drawing aid](drawing_aids) §11. Hidden with **Display → Show → Drawing aids**,
  it still stops the automatic connections. (#1866)

---

## 2. The Connections toolbar

The **Connections** toolbar adds, with one click, the pieces that join wires.
The kinds are:

| Kind | Piece |
|---|---|
| Corner | an angle between two wires |
| T-junction; *T-junction, mirrored*; *T-junction, double wire at the branch, from the left* / *from the right* | a branch off a wire; the last two draw the branch as a double wire |
| Interruption point | a wire that continues elsewhere |
| *Outgoing cross-reference* / *Incoming cross-reference* | the folio report to and from another sheet — see [Linking wires across pages](folio_links) |

Each button's menu chooses which symbol it places:

| Menu entry | Meaning |
|---|---|
| **Use the symbol highlighted in the collection** | The symbol selected in the collection panel is used. If none is, you are told: *Highlight a symbol in the collection first.* |
| **Default symbol** | The built-in symbol. |

Every button is a command with a shortcut entry (*Diagram editors*), none
assigned by default, and the toolbar can be changed in
[Customising QElectroTech](customising).

### A new corner or T-junction replaces the one under it

Tick **A new corner or T-junction replaces the one under it** (*Settings →
Configure QElectroTech → General*, tab **Mouse and input**, group **Drawing and
moving**; off by default) and a corner or T-junction from the Connections toolbar
placed exactly where another one stands takes its place:

* the old symbol goes;
* each of its wires moves to the new symbol's terminal at the same point, keeping
  its colour, section and text;
* a wire with no terminal at that point goes with the old symbol;
* one undo brings the old symbol back together with its wires.

That turns a corner into a T-junction, or a T-junction into its mirror image,
without deleting and redrawing the wires. Unticked, both symbols stay. Added in
#1670.

### A drag places one on every wire it crosses

Dragging a corner, T-junction or folio report while placing it puts one on every
wire the drag crosses. That always worked in a project with automatic
connections. Tick **With "auto conductor", a drag places a connection symbol on
every wire it crosses** (same group; off by default) and a project with *Automatic
creation conductor (s)* (Project menu) but **without** automatic connections gets
the same copies. Each copy is joined once by an ordinary, selectable wire, the way
*auto conductor* joins a single symbol placed in line. Unticked, a drag places one
copy. Added in #1872.

### A T-junction drawn as a dot

**Edit → Symbols → Show as a dot** draws a selected T-junction as lines and a
filled dot where they meet. See
**[Symbols already on the sheet](placed_symbols)** §3. Added in #1792.

---

## 3. Chained folio reports

With **Enable chained folio reports for report elements** ticked, folio report
elements with the same label are chained in a forward / backward sequence, so a
wire can run across **three or more folios**, each report pointing to the next
and the previous.

It is set in two places:

* *Settings → Configure QElectroTech → General*, tab **Projects**: the default. New projects get it ticked.
* The project's own properties: the same tick box, per project.

See [Linking wires across pages](folio_links).

---

## 4. A cable across wires, from a script

`qet.addCable` draws a cable the way the cable tool does: the line from
`(x1, y1)` to `(x2, y2)` on the folio becomes the cable's trunk, and **every
wire the line crosses becomes the next core, in order along the line**, with
the colour the core list gives for that place. It is one undo step.

```javascript
// cable W1 across the wires between (100, 200) and (300, 200) on folio 0
var uuid = qet.addCable(0, "W1", "LiYY 4x1", ["BN", "BU", "BK", "GNYE"], "12 m",
                        100, 200, 300, 200);
```

| Argument | Meaning |
|---|---|
| `folioIndex` | the folio |
| `designation` | the cable's name; empty takes the next free name |
| `type` | the cable type |
| `coreColors` | colours, in order along the line |
| `length` | the length, as text |
| `x1, y1, x2, y2` | the two ends of the line |
| `conductorUuids` (optional) | the uuids of the crossed wires that take part; the others are left alone. Each must be crossed, and named once. Omitted, every wire crossed is taken |

It returns the cable's uuid, or an empty string. A wire already held by another
cable is **not** taken from it: the call is refused, because a script cannot
answer the question the tool's dialog asks (whether to move it). `qet.cables()`
lists the cables of the project. Reading and editing a cable afterwards, and drawing
further sections of it, are in [Scripting](scripting#cables). The `qet` MCP server offers the same, see
[MCP server](mcp_server) and [Scripting](scripting).

---

## 5. Connecting terminals with a lasso

Hold **Ctrl** and drag on an empty part of the sheet: a free-hand outline
follows the mouse. When you let go, a small menu offers **Connect the selected
terminals**. Choosing it wires together every terminal inside the outline, as
one potential, in one undo step (*Creation of conductors*).

* It needs at least two terminals inside the outline; with fewer, nothing is
  drawn.
* The new wires take the properties of the potential they join, if one of the
  terminals already has wires; otherwise the sheet's default wire properties.
  They are numbered by the project's wire numbering.
* With the project's [wires-per-terminal rules](wires_per_terminal) on and set
  to chain, the terminals are chained one to the next instead of joined in a
  star, and a terminal already full is skipped.
* The outline selects nothing: it is only for this command.

---

## 6. Pasting a circuit several times

Right-click a selection → **Multiple paste** copies it several times in a row,
each copy offset from the one before. The copies are shown on the sheet while
you change the values.

| Control | Default | What it does |
|---|---|---|
| **offset** **x:** / **y:** | 100 px, 0 px | the distance from one copy to the next, -1000 to 1000 px |
| **Number of copies** | 1 | how many copies |
| **Auto-connection** | off | each copied symbol is wired to the free terminals in line with its own, the way the automatic connection of §1 would; the wires are numbered |
| **Self-numbering of elements** | off | the copied symbols take the next numbers of their numbering, copy by copy |
| **Self-numbering of conductors** | off | the wires of the copied symbols are numbered |

**OK** places them all in one undo step, *Multi-paste*; **Cancel** removes the
preview. To repeat a block of circuit along a sheet, draw one, select it, and
paste it as many times as needed with an x offset of one circuit width.

---

## See also

* [Symbols already on the sheet](placed_symbols)
* [Drawing aids](drawing_aids)
* [Terminal strips](terminal_strips)
* [Wires per terminal](wires_per_terminal)
* [Conductors](conductors)
* [Linking wires across pages](folio_links)

> Checked against build `7d5728e20` on 2026-12-05 (by hand: §5, a Ctrl lasso round two free terminals of a PLC module, which drew one numbered wire between them; §6 and the Connections names read from source). Sections 1-4: checked against build `b49ce16c4` on 2026-11-27 (read from source).

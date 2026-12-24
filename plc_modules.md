# PLC modules: I/O tables and linking a wire to a specific point

A PLC module (an I/O card, a controller) is drawn as one **master** element
that lists every I/O point it has, and each wire leaving it is a separate
**slave** element that gets linked to exactly one of those points — so the
drawing always shows which physical terminal a given wire actually attaches
to, with its address, function text and comment carried along automatically.

This is a specific case of QET's general master/slave mechanism — the
**[Linking elements](element_linking)** page (§2, §5) documents the
`.elmt` data format this is built on. This page is the workflow: how to
author a PLC master's I/O table, how to link a slave to a specific entry,
and what the linking widget actually shows you.

> Source: `sources/ui/plclinkwidget.{cpp,h}` (linking UI),
> `sources/editor/ui/elementpropertieseditorwidget.cpp` (I/O table editor),
> `sources/editor/graphicspart/partplctable.{cpp,h}` (symbol placeholder),
> `sources/properties/elementdata.h` (the `PlcIO` data itself).

---

## 1. Authoring a PLC master

In the Element Editor, under **File → Element properties**, set the
element's type to **Master** and its master type to **PLC module**. This
does two things the ordinary master editor doesn't:

- Hides the *max slaves* and *contact groups* controls entirely — a PLC
  master doesn't cap how many slaves may attach to it as a whole (see §5
  for what actually limits it).
- Replaces them with a **PLC Configuration** group: an I/O table you build
  row by row with `+`/`-` buttons.

Each row is one I/O point:

| Column | Holds |
|---|---|
| Type | one of six values — see below |
| Address | e.g. `1.0`, `1.1` |
| Function | free text, e.g. `Motor K1` |
| Annotation | free text |
| Cross-reference | **auto-filled once a slave links here — leave it blank** |

A second table alongside it sets how many terminals that row has (1–4) and
their labels; leaving labels blank falls back to `T1`, `T2`, … automatically.

**The six I/O types** are digital/analogue/universal, each input or output:
Digital input, Digital output, Analogue input, Analogue output, Universal
input, Universal output.

**On the symbol's own drawing**, add a *PLC Table* part (from the drawing
tools, alongside line/rectangle/terminal) and position it where the live
table should render. It's a placeholder only — you're marking where the
table goes and sizing space for it, not drawing the table's contents; the
actual rows come from the I/O table above, filled in at runtime from every
slave that ends up linked to this master.

---

## 2. Authoring a PLC slave

A slave that represents one wire from one PLC I/O point needs `link_type`
set to **Slave**, and in the **state** list — not the type list — pick
**PLC slave**. This is the one entry in that list that isn't really a
state: choosing it sets `type = plc` and `state = Other` behind the scenes,
and disables the ordinary type list, exactly as documented in
**[Linking elements §3](element_linking#3-slave-elements)**.

---

## 3. Linking a slave to a specific I/O entry

Both elements need to already be placed somewhere in the project — the
master on any sheet, the slave wherever its wire actually is. Then:

1. Select the slave on its diagram and open its properties. Because its
   type is PLC, the properties panel shows an **Programmable Logic Controller (PLC)** tab
   instead of the ordinary single-link widget.
2. That tab lists every PLC master in the project as an expandable tree —
   `Master label (folio N)`, each expanding to its I/O rows with columns
   for Label/Type/Address/Function/Annotation/Terminals.
3. **Already-linked rows are struck through and greyed out**, with a
   tooltip naming which slave holds them — they can't be selected.
4. Right-click a free row → **Log in**. The link is made immediately
   and is undoable like any other edit.

Once linked, the tab changes shape: the tree disappears, replaced by
**This element is already linked**, a **Unlink** button, and **View this item**
(jumps to and highlights the master on its sheet). Unlink first if you
need to attach the slave somewhere else — there's no direct re-link.

### Finding the right row in a large project

- **The search field filters live**, across every master's rows at once —
  by label, type, address, function or comment text, whichever column
  matches.
- **"Hide connected elements"** hides every already-linked row (and
  collapses a master entirely if all of its rows are taken). This is a
  per-user preference, remembered between sessions — check it once and it
  stays checked.

---

## 4. What updates automatically, and what doesn't

- **The cross-reference column fills in once you link** — don't type
  anything into it yourself while authoring the master; it's overwritten
  by whichever slave ends up attached.
- **Terminal labels come from the I/O row's own terminal-count/labels
  table**, not from the slave.
- **The master's drawn table repaints live when a linked slave moves** —
  `MasterElement::connectSlavePositionUpdates()` wires slave position
  changes straight to the master's repaint, so nothing needs a manual
  refresh after moving a wire.

---

## 5. A PLC master's own "full" behaviour is not what you'd expect

An ordinary master (coil, protection, commutator) with `max_slaves` set
disappears entirely from linking UIs once it hits that count — the
**"hidden"** note in this widget exists for exactly that case. A **PLC
master never does this**, checked directly: `max_slaves` is forced to `-1`
for a PLC master (§1), and `MasterElement::isFull()` has no PLC-specific
branch — it only ever checks `max_slaves` or contact-group count, neither
of which a PLC master has.

So a PLC master whose I/O table is completely linked **stays visible** in
the tree — every one of its rows will simply show struck-through, with the
master item itself collapsing out of view only if the *hide linked*
checkbox is on and hides every child. It is not reported as full, because
per-row capacity (one slave per I/O entry) and whole-master capacity
(`max_slaves`) are two different, independently-tracked limits, and only
the second one is what "full" means anywhere else in QET.

---

## 6. What this shares with, and doesn't share with, ordinary master/slave

Same rules as any master/slave pair: a link needs matching types (a PLC
slave can only take a PLC master's I/O entry, never an ordinary master's
slot, and vice versa) and a free target. Everything else is different in
shape:

| | Ordinary master/slave | PLC master/slave |
|---|---|---|
| What a master offers | up to `max_slaves` slots, or explicit contact groups | one row per I/O point, no overall cap |
| What "full" means | slot/group count reached | never, at the master level — only per-row |
| What the link carries | which contact this slave represents | which I/O point, with address/function/comment |
| Where you pick the target | inline on the diagram (single-link widget) | a searchable, filterable tree of every master in the project |

---

## 7. The channel's cross reference follows its card

A linked channel symbol keeps where its card stands, as `%{plc_crossref}`. It
is written when the two are linked. It now follows the card, the same way an
ordinary contact follows its coil, when any of these change:

| What changes | Example |
|---|---|
| the card moves | dragged from C3 to E12 |
| the card's own information | its label |
| the card's folio | its information, its rows and columns, its row letters |
| the folios | put in another order, one added or removed |
| the project | its information, or the PLC cross reference formula in *Project properties* |

![The same channel symbol twice: I0.0 PUMP RUNNING (1-C3) with its card at C3, and (1-E12) once the card was dragged to E12](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/plc-crossref-follows.png)

The new place is written into the channel symbol, so the drawing, the project
database and the exports agree. A drag writes it once, when the card lands in
another cell. *Undo* of the move puts the old place back.

A project saved by an older version after its card moved shows the right
cross reference once opened. A channel symbol on a folio that is not built
yet is put right when its folio is built.

Added in #2125.

---

## 8. Checking for loose ends

The Check panel has a row **PLC channels** (IEC 61082-1, 7.4.7). It lists:

| Finding | Means |
|---|---|
| `-A1, entry 4 (I0.3): no channel symbol` | no channel symbol is linked to that entry of the card |
| `-B9: PLC channel symbol linked to no card` | the channel symbol says nothing about where its card is |

It is off until you switch it on: tick **PLC channels** among the checks of
*Project properties → General*, or right-click its row in the Check panel and
choose **Switch this check on for this project**. Then run
*Project → Check project*.

![The Check panel: PLC channels (10), with -A1, entry 3 (I0.2): no channel symbol and the entries after it](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/plc-check-loose-ends.png)

A card or channel with no label is named by its symbol's name. A spare entry
can be accepted (right-click → **Accept this finding...**). It is known by its
address, so it stays accepted when entries are added above it.

Added in #2126.

### One address used twice

> **Status: pending.** This section describes
> [PR #2282](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2282),
> not yet merged. Nothing here works until that lands: check the PR before
> trying it in your own build.

When two channels have the same address, such as `I0.2`, one of them is wrong, and
the program reads or drives the wrong device. The check **PLC addresses used
twice** lists every such address with the channels that have it. A double-click
goes to the channel's symbol, or to the card when the channel has none. It is off
until you switch it on, as **PLC channels** is.

* Letter case, spaces and a leading `%` make no difference: `%i0.2` is `I0.2`.
* An address with no letter, such as `1.0`, is compared among channels of one
  type only: an input and an output may both be 1.0.
* A number of one or two digits is taken as the place on the card, and compared
  within that card.
* An address with a `?` still to be answered is left out, and a card drawn on
  several folios counts once.
* **Two PLCs that each have an I0.0** are listed too, unless each is in its own
  plant and the option **Duplicates: a wire number is unique within its plant
  (=)** is on (*Project properties → General → Checks*).

![Two PLC cards that both have the address I0.2, and the Check panel naming -A1, channel 3 and -A2, channel 2](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/plc-address-twice.png)

---

## 9. Ready-made cards and channels in the collection

> **Status: pending.** Everything in this section describes
> [qelectrotech-elements#103](https://github.com/qelectrotech/qelectrotech-elements/pull/103),
> not yet merged. Nothing here works until that lands — check the PR
> before trying any of this against your own build. This section will drop
> this notice once it does.

The collection has a folder **Split PLC (cards and channels)**, under
*Electric › All-pole › Electronics › PLC and controllers*. Every symbol in it
is ready to link, with no authoring (§1, §2) needed:

| Symbol | Kind | Comes with |
|---|---|---|
| PLC card, 8 digital inputs | PLC master | I/O table I0.0 … I0.7, one card terminal each |
| PLC card, 8 digital outputs | PLC master | Q0.0 … Q0.7, one card terminal each |
| PLC card, 4 analogue inputs | PLC master | IW0 … IW6, two card terminals each |
| PLC card, 4 analogue outputs | PLC master | QW0 … QW6, two card terminals each |
| PLC channel, digital input / output | PLC slave | one terminal, input above, output below |
| PLC channel, analogue input / output | PLC slave | two terminals |

A card draws its table beside it: address, function and cross reference. It
has supply terminals L+ and M on top, and its designation above it on the
left. Edit the addresses, functions and terminal numbers of each card in its
properties.

![Card -A1 with its table: Address, Function, Cross-reference; I0.0 PUMP RUNNING 2-D3 and I0.1 LEVEL HIGH 2-D7](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/plc-split-cards.png)

A channel shows:

- its entry's address in its box;
- the card's terminal numbers at its terminals;
- the card's designation on its left (IEC 61082-1, 7.1.6.1);
- the entry's function on its right.

Its cross reference to the card is QElectroTech's own, under the designation.

![Three channels: -A1 I0.0 PUMP RUNNING (1-C3), -A1 I0.1 LEVEL HIGH (1-C3), -A2 IW0 TANK LEVEL (1-F3), with terminal numbers](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/plc-split-channels.png)

The names are in English, French, German, Spanish, Italian, Dutch, Polish,
Portuguese and Czech.

Added in qelectrotech-elements#103.

---

## 10. Placing a channel where it is used

IEC 61082-1 (7.4.7) draws each channel on the sheet where its circuit is.
**Project → Place a PLC channel...** places it there, linked, without going
through §3:

1. Open the sheet the channel belongs on.
2. Choose *Project → Place a PLC channel...*. The list shows the free entries
   of every PLC card of the project: number, type, address and function.
3. Pick an entry. *Channel symbol* shows the symbol it will be drawn with.
4. Press **Place**, or double-click the entry.
5. The channel follows the mouse: click where it goes. It is linked to the
   entry in the same undo step, so one *Undo* takes it away, link and all.
6. With **Then place the next free entry of the card** ticked (the default),
   the next free entry follows. Press Escape or right-click to stop.

![The Place a PLC channel dialog: -A1 (folio 1) with entries 3 to 8, I0.2 to I0.7, and -A2 (folio 1) with entries 2 to 4; Channel symbol: PLC channel, digital input; Then place the next free entry of the card, ticked](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/plc-place-channel-dialog.png)

The symbol is the split PLC channel of the entry's type from the collection
(§9), when the collection has it. **Choose...** picks another one, which must
be a PLC channel symbol (§2). On a card that mixes types, each type takes its
own symbol. Entries whose type has no symbol are left out, and the status bar
says so.

Below, I0.2 and I0.3 of -A1 were placed with two clicks and a right click:

![Sheet 2 with the channels drawn before, and two new ones below them: -A1 I0.2 and -A1 I0.3](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/plc-place-channel-sheet.png)

| Situation | What happens |
|---|---|
| every entry of every card is linked | the dialog says *No PLC card of this project has a free entry.* |
| no symbol for the entry's type | *Channel symbol* reads *none: choose a PLC channel symbol*; *Place* asks for one |
| a symbol that is not a PLC channel is chosen | it is refused, with the reason |
| the sheet is read-only | the status bar says so, and no dialog opens |

Added in #2128.

---

See also: **[Linking elements](element_linking)** ·
**[Elements XML](elements_XML)**

> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; the text on one address used twice is about an open pull request: tried on a build of that branch, which is where its picture comes from). Nothing else on the page re-checked.
> Earlier: checked against build `10144e3e2` on 2026-12-09 (§10: by hand on that build, two channels placed on sheet 2 with the collection's symbols, the card's table showing them, and Undo; ctest `tst_plcchannelplacement`). Earlier: checked against build `735bd2aef` on 2026-12-09 (§7: by hand on build `6dace9526`, a card dragged from C3 to E12 and back with Undo, and ctest `tst_plccrossref`; §8: by hand on that build, Check project on a project with two cards and a loose channel, and ctest `tst_plclooseends`; §9: the symbols of qelectrotech-elements#103 placed, linked and checked by hand, and found in the collection search).

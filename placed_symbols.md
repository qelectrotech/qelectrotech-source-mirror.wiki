# Symbols already on the sheet: select, replace, show as a dot, bring up to date

Commands that work on symbols you have already placed, instead of placing new
ones. The first three are in the **Edit** menu, under **Selection** and
**Symbols**, and in the folio's right-click menu. The last two are in the
**Project** menu.

| Command | Does | Section |
|---|---|---|
| **Edit → Selection → Select the same symbols** | selects every symbol drawn from the same definition as the selected one | [1](#1-select-the-same-symbols) |
| **Edit → Symbols → Replace the symbols...** | puts another symbol in place of each selected one, keeping place, label and wires | [2](#2-replace-the-symbols) |
| **Edit → Symbols → Show as a dot** | draws a selected T-junction as lines and a filled dot | [3](#3-a-t-junction-shown-as-a-dot) |
| **Project → Update elements from the collections** | brings the project's copies of symbols up to date with their collection | [4](#4-update-elements-from-the-collections) |
| **Project → Lay out the symbol texts as in the symbol** | puts the texts of placed symbols back where their definition places them | [5](#5-editing-a-placed-symbol-and-its-texts) |
| **Terminals** tab of a symbol's properties | shows, hides and renames each terminal's name for this copy | [6](#6-the-names-of-a-symbols-terminals) |

![The Symbols submenu of the Edit menu: Replace the symbols..., Show as a dot, Find in the panel](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/placed-symbols-menu.png)

None of these has a default shortcut. Each is registered, so you can give it
one on the Shortcuts page (see [Customising QElectroTech](customising)).

---

## 1. Select the same symbols

**Edit → Selection → Select the same symbols** (also in the right-click menu of
a selection) selects every symbol on the sheet that comes from the same
definition as a selected symbol, and deselects everything else, the way
*Select all conductors* does. Several kinds can be selected at the start.

The command is greyed out unless a symbol is selected.

Use it to change all symbols of one kind at once, for example their texts with
the text format painter (see [Drawing aids](drawing_aids) §9).

Added in #1777.

---

## 2. Replace the symbols

**Edit → Symbols → Replace the symbols...** (also in the right-click menu)
asks for a symbol in the collections, then puts it in place of **each selected
symbol**. One undo step covers all of them.

Each new symbol takes over from the one it replaces:

| Taken over | |
|---|---|
| place, rotation and mirroring | the new symbol stands where the old one stood |
| identification | label, formula, plant, location, function and comment |
| wires | each wire goes to the new symbol's terminal **at the same point** |

![The dialog Replace the symbols... opens: Open an element, a tree of the collections to pick the new symbol from](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/placed-symbols-replace-dialog.png)

### Finding the new symbol: search and "Only symbols that fit"

(PR [#2154](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2154)) The dialog that picks the new symbol (its title is **Open an element**) has a **Search...** field above the tree and, for this command only, an **Only symbols that fit** box.

![The Replace the symbols dialog with the search "fuse" typed and Only symbols that fit ticked: the tree shows only the matching symbols, with their folders open](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/symbol-dialog-search.png)

| Control | What it does |
|---|---|
| **Search...** | filters the tree as you type, 300 ms after the last key. Under three letters nothing changes. Several words joined with `+` find any of them. What matches is shown with its folders open, the rest is hidden; the field has a clear button |
| Down arrow in the field | moves into the tree |
| a symbol selected with the arrow keys | is picked as a click picks it, so Search, Down and Enter works |
| Enter | opens the picked symbol. When the dialog opens a symbol, the first symbol a search finds is picked for you |
| **Only symbols that fit** | shows only symbols of **the same kind** as the selected ones, with or without a search: terminals for a terminal, a coil for a coil, a contact for a contact. The kind is the symbol's type (simple, master, slave, terminal...); if the selection mixes kinds, every kind is offered. **Off by default**, and the choice is remembered |

The number of connections is not part of "fit": a two-terminal terminal can be replaced by a four-terminal one, and the wires are carried over as described above.

The same search field is in every dialog that picks a symbol from the collections (opening a symbol in the symbol editor, for instance); only **Only symbols that fit** is specific to replacing. **Only symbols that fit** reads the kind of every symbol, so it takes longer in a big collection.

A terminal at the same point comes first. A terminal that moved is found by its
name. A wire that finds no terminal on the new symbol is removed, and a message
says how many. Undo brings the old symbol and its wires back.

Added in #1867.

---

## 3. A T-junction shown as a dot

A T-junction symbol shows which way the branch leaves the line. A plain
junction dot on a straight line is the classic way to draw a branch, so each
T-junction can be shown that way.

Select one or more T-junctions and tick **Edit → Symbols → Show as a dot**
(also in the right-click menu). The symbol is drawn as the lines from its
terminals to the point where they meet, with a filled dot there, the size of a
wire junction dot. Untick it to get the symbol's own drawing back.

![A T-junction drawn with its own symbol, a black block](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/placed-symbols-dot-before.png)

![The same T-junction after ticking Show as a dot](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/placed-symbols-dot-after.png)

* A T-junction is any symbol with three terminals, two of them facing away from
  each other and the third off the line between them. That covers the shipped
  T-junctions and your own. Other symbols do not offer the command.
* The choice is saved with the project, in the project database too.
* One undo step.

See also [Wiring tools](wiring_tools).

Added in #1792.

---

## 4. Update elements from the collections

Placing a symbol from a collection stores a **copy** of it in the project. Placing
it again reuses that copy as long as both carry the same uuid. So when you edit
a symbol in your collection afterwards (the element editor keeps its uuid), a
project that already holds it never sees the change. The only way to bring it up
to date used to be deleting and placing every instance again, which also deletes
their wires.

**Project → Update elements from the collections** does it:

1. It compares each symbol copy in the project with the symbol at the same path
   in the user, company or common collection (the first that has one). Terminal
   uuids are left out of the comparison, and so are whitespace and comments
   between tags.
2. If every symbol matches, it says so. Otherwise a question says how many
   differ, with their names in the details, and asks you to confirm.
3. The copies are replaced, the placed symbols are redrawn, and the wires stay
   connected. The project is marked modified. **It cannot be undone.**

A new size and hotspot are taken over as long as the terminals stay where they
are. The wires and the symbol do not move; only the symbol's frame (its hover
outline and the area that catches clicks) follows the new definition. A symbol
whose terminals changed keeps its old drawing and is listed.

**Project → Reload element drawings** is the older command: it redraws from the
copy already in the project, and skips symbols whose terminals changed. It also
takes over a new frame.

### When the insertion point moved

Some symbols are redrawn with their insertion point on a connection point (see
[Using the element editor](element_editor) §10). The whole drawing then moves
against its origin, and by default the update leaves such a symbol on its old
drawing and lists it.

Tick **Updating the elements moves a symbol whose insertion point moved**
(*Settings → Configure QElectroTech → General*, tab **Collections**; off by
default) and the update spots a drawing that moved as a whole: every terminal of
the new version is an old one moved by the same offset. Each terminal keeps its
uuid, so saved wires find it again. Each placed copy is moved back by that
offset, turned with the symbol, so its terminals, wires and texts stay where
they are on the sheet. If a terminal moved on its own, the symbol keeps its old
drawing and is listed, as before.

Added in #1718, #1794 (indentation and comments no longer count as a change:
before, nearly every symbol was listed), #1896.

---

## 5. Editing a placed symbol and its texts

**Edit the element** (from the symbol's properties) opens it in the element
editor. What changed in 2026-11:

* **Saving in the element editor redraws the placed symbols** of that definition
  at once, and takes over the new frame (size and hotspot). Before, they kept
  the old drawing until *Reload element drawings*, which skipped nearly every
  symbol because the editor recomputes the frame on each save.
* **Find in the panel** (the symbol's properties, and **Edit → Symbols**) unfolds
  the tree of the collections down to the symbol and scrolls to it.
* **Project → Lay out the symbol texts as in the symbol** lays out the texts of
  the selected symbols again as their definition does: position, font, size,
  frame and alignment. With no symbol selected it works on the whole project,
  after a question. Texts are matched by what they show (`text_from`, the
  information name or the composite text), in the definition's order. What a text
  says and its colour stay. One undo step. A symbol's label and comment do not
  follow the definition by themselves, because every placed symbol keeps its
  own copy of the symbol's texts; this command is how you re-lay them out.

| Setting | Default | Effect |
|---|---|---|
| *Find and edit a placed element in the collection it was taken from* (*Settings → Configure QElectroTech → General*, tab **Collections**) | off | **Find in the panel** and **Edit the element** go to the file in the collection rather than the project's copy. Saving it there updates the open projects that use it, as *Update elements from the collections* would. |

Added in #1799.

### The properties dialog on macOS

On macOS the properties dialog of a symbol, shape or picture opened fixed over
the window and could not be moved, so it hid the drawing it edits. It now opens
as a normal window you can move. On every system it blocks every QElectroTech
window while it is open, not only the one it came from, and **Edit the
element** closes it before the element editor opens. Added in #1951
(bugtracker #275).

---

## 6. The names of a symbol's terminals

Every symbol that has terminals has a **Terminals** tab in its properties: in the
selection panel on the right when you click the symbol, and in the properties
dialog when you double-click it. A symbol with no terminal says
*This symbol has no terminal.*

![The Terminals tab of a relay coil: two rows, A1 and A2, each with Show ticked, the name, the font button and Reset](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/placed-symbols-terminals-tab.png)

The tab has one row per terminal:

| Column | Does |
|---|---|
| **Show** | tick to draw the terminal's name on the sheet, untick to hide it |
| **Name** | the name itself, editable |
| **Text properties** | opens the **Text properties** dialog, the same settings the element editor has for a terminal name: font, X and Y position, rotation, alignment, colour, frame. The button shows the current font |
| **Reset** | takes back the values of the symbol's definition for this terminal |

Nothing here changes the definition (the `.elmt` file) or the other copies of the
symbol. A symbol placed three times can show three different names. A project in
which nothing was changed is saved exactly as before.

**Where the name for this copy is used.** Wherever the drawing shows the
terminal's name: the drawing itself, exports, the cable list, terminal strips and
the project database.

**Where the definition's name is still used.** Where a terminal has to be told
apart by its name rather than shown with it: the pins of a device type, and the
matching of terminals when you [replace a symbol](#2-replace-the-symbols). So
renaming one copy cannot break either.

**Names from the master.** A terminal that takes its name from the master it is
linked to (a PLC module's or a contact group's terminal) keeps the master's name:
its **Name** field is greyed out, with the tooltip *The name comes from the master
this terminal is linked to*. **Show** and **Text properties** still work.

In the selection panel each change is applied as you make it, and the typing of
one name is a single undo step. In the properties dialog one step covers all the
changes. This is a different page from the **Terminal** page that terminal
symbols (strip terminals) have, with **Form** and **Stage**; see
[Terminal strips](terminal_strips#a-terminals-form-and-stage).

Added in #2015.

---

## See also

* [Using the element editor](element_editor)
* [Managing collections](collection_browser)
* [Wiring tools](wiring_tools)
* [Symbol texts](symbol_texts)
* [Terminal strips](terminal_strips)
* [Preferences reference](preferences)

> Checked against upstream master `98d04e2a9` (build-fast of that tree) on 2026-12-14 for the search and **Only symbols that fit** (by hand: a step was selected in `grafcet.qet`, Replace the symbols opened, the search typed with the box ticked on a small collection; the unticked default and the unfiltered result were seen too). Not run: the Down and Enter keys, the `+` search and a selection of mixed kinds, which are read from `elementdialog.cpp`.

> Checked against build `3a06a1c6d` on 2026-12-01 (by hand: section 6, the Terminals tab, was run on that build; where the per-copy name is used and the undo steps were read from source; the earlier sections were checked on build `b49ce16c4`).

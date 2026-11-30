# Showing and hiding kinds of items

A busy sheet carries a lot besides symbols and wires: every symbol's label
and terminal numbers, wire numbers, notes, frames, pictures, tables and
cross-references. Sometimes you want to see only the circuit — to check the
wiring at a glance, or to read a crowded corner. **Display ▸ Display** hides whole kinds of items at once, on every sheet, and shows
them again just as easily.

It was asked for in
[bugtracker #301](https://qelectrotech.org/bugtracker/view.php?id=301)
(show and hide text fields and symbols separately).

Menu names are given in French, as QElectroTech shows them until the
translations are updated, with an English gloss in italics.

---

## 1. Using it

Open **Display ▸ Display**. Each kind of item has a tick; all are ticked
to start with. Untick one and every item of that kind disappears from every
sheet of every open project. Tick it again and they all come back.

![The Display menu with its Show submenu open: Element texts, Conductor texts, Text fields, Shapes, Pictures, Tables and Cross-references, all ticked](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/show-hide-menu.png)

| Tick | *English* | Hides |
|---|---|---|
| **Element texts** | *Symbol texts* | the texts of each symbol you can edit on the sheet: its label, terminal numbers, information fields |
| **Conductor texts** | *Wire texts* | wire numbers and the other texts on wires |
| **Text fields** | *Text fields* | free texts placed on the sheet |
| **Shapes** | *Shapes* | lines, rectangles, ellipses, arcs, polylines and curves |
| **Pictures** | *Pictures* | pictures — see **[Pictures on a sheet](pictures)** |
| **Tables** | *Tables* | parts lists and summaries placed on a sheet |
| **Cross-references** | *Cross-references* | the cross-references drawn under coils and contacts — see **[Linking elements](element_linking)** |

**Symbols and wires always stay.** A text that is drawn as part of a symbol
itself (in the element editor), rather than as one of its editable texts,
stays too: it belongs to the symbol's drawing.

![Left: part of a control circuit with its labels, terminal numbers and wire numbers. Right: the same with Element texts and Conductor texts unticked — only the symbols and wires are left](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/show-hide-before-after.png)

## 2. The status bar keeps count

While anything is hidden, the right-hand end of the status bar says how many
kinds are, for example *2 kinds of items hidden* (*2 kinds of item
hidden*); its tooltip points back to **Display ▸ Display**. With
everything shown, the message goes away. So a sheet that looks emptier than
it should is never a mystery.

## 3. What a hidden item does, and does not do

| | While its kind is hidden |
|---|---|
| On screen | not drawn, on every sheet of every open project |
| Selecting | cannot be selected, so **Ctrl+A**, a selection box, copy, cut and delete all skip it — nothing hidden is moved or deleted by accident |
| Printing, PDF, image export | left out: what you print is what you see |
| DXF export | left out too |
| New items | an item of a hidden kind that you add, paste or that a project brings in when it opens starts hidden as well |
| Items that hide themselves | a wire number switched off in the wire's properties, or hidden by *one text per potential*, stays hidden when you show the kind again: showing a kind brings back only what this menu hid |

## 4. It is a way of looking, not a change to the project

- **Nothing is saved in the project.** The file is the same whatever you
  hide; someone else opening it sees everything.
- **Nothing is saved between sessions either.** Like the grid, it is a view
  setting: every kind is shown again the next time QElectroTech starts.
- It applies to all open projects together, not one project or one sheet.
- Hiding and showing is not an edit, so there is nothing to undo.

## 5. Limitations

- **Zoom to fit still counts hidden items.** **Zoom content**
  (Ctrl+8) leaves room for them.
- **This menu knows only whole kinds.** To hide *some* texts, or the items
  of one trade, put them on named layers: see **[Layers](layers)**. Layers
  are saved in the project; this menu is not.
- The symbol editor has no such menu.

---

## See also

- **[Finding your place on a sheet](navigating_folios)** — the other view
  settings: header bars, cell limits, zoom
- **[Printing and exporting](printing_and_export)** — what reaches paper,
  PDF and images
- **[Layers](layers)** — named layers of your own: show, hide, lock and leave out of the printout
- **[DXF import & export](dxf)** — DXF layers
- **[Conductors](conductors)** — wire numbers and their own show/hide setting

> Checked against build `3a06a1c6d` on 2026-12-01 (the note on named layers and its link; the rest of the page not re-run).

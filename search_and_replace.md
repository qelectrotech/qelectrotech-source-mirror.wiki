# Search & Replace

Bulk-edit properties across a whole project: sheet titles, element labels
and information, conductor text, independent text. Despite the name,
**this isn't text find/replace** — see §2 for what it actually does.

Source: `sources/SearchAndReplace/` — `searchandreplaceworker.{cpp,h}` (the
logic), `ui/searchandreplacewidget.cpp` (the main scoping tree),
`ui/replace*dialog.cpp` (the per-category editors).

---

## 1. Scoping what gets changed

**Edit → Search / Replace** (Ctrl+F) opens a panel at the bottom of the
window. At first it shows only the **Find** box: the part that changes things
is hidden. Click **Show advanced options**, the last button at the right of
the Find bar, to show the **Replace** row (**Sheet**, **Element**,
**Conductor**, **advanced**, **Replace**, **Replace all**) and the tree of
matches below it.

1. Type in **Find** to narrow the tree, or leave it empty: the tree then
   holds everything in the project.
2. Untick anything in the tree that should be left alone.
3. Click **Sheet**, **Element** or **Conductor**, fill in the window it opens
   (§2) and press **OK**. The button now reads, for example,
   **Sheet [edited]**. Nothing has changed yet.
4. Press **Replace all** to apply it to every ticked match, or **Replace**
   for only the match selected in the tree.

Example: to give a title-block variable such as `%{project}` the same value
on every sheet, leave **Find** empty, click **Sheet**, open the **Custom** tab
(it lists the custom variables of the sheets and their templates), type the
value, press **OK**, then **Replace all**. See
**[Title blocks](title_blocks)**.

The main dialog is a tree of everything matched, grouped by kind:

- **Sheets**
- **Text fields** (independent text)
- **Elements**, further split into simple / master / slave / sheet-report /
  terminal — the same categories **[Linking elements](element_linking)**
  documents
- **Conductors**

Right-click a sheet in the tree for **Select the elements/conductors/texts
of this sheet** — jumps straight from a search result to a real selection on
the canvas, useful for checking a match before you commit to changing it.

---

## 2. It sets values, it doesn't find-and-replace text

Each category opens a dialog with one field per property (label, comment,
sheet title, conductor colour…). **Leave a field blank and that property is
left completely untouched** on everything matched. Fill one in, and it
**replaces the value outright** — not a substring swap, the whole field
becomes what you typed.

That distinction matters: there is no "find X, replace with Y" pattern
matching here for text content. If you want that, you're setting every
matched item's field to the exact same new value.

### Clearing a field on purpose

Since an empty box already means "don't touch this," blanking a field needs
a separate signal — a **checkbox next to each field** does that: check it
and the field disables, and that property is cleared on every match rather
than left alone. Internally this works via a reserved sentinel string
(`SearchAndReplaceWorker::eraseText()`) that the checkbox sets for you; you
never type it yourself.

So each field has three real states: blank (leave alone), checked (erase),
or filled in (overwrite) — not the usual two.

---

## 3. What's editable per category

Matches `SearchAndReplaceWorker`'s four target types:

| Category | Typical fields |
|---|---|
| Sheet | title, author, indexrev, and other title-block fields |
| Element | label and the standard element-information fields |
| Conductor | wire number, formula, function, tension/protocol, wire colour, wire section, drawn colour and second colour, two-colour on/off, dash size, line style, thickness, show-text, text size, text rotation on horizontal and vertical runs, both alignments, and the single-line symbols |
| Independent text | the text content itself |

The **advanced** button opens a mode that combines several of these into one operation across
mixed selections, rather than working through sheets/elements/conductors
one dialog at a time.

> **Two conductor fields are missing: Cable and Bus.** They are the only
> conductor properties Search & Replace does not touch, in either the simple or
> the advanced path — which is awkward, because a cable name repeated across
> forty wires is exactly what you would want to rename in one go. Adding them is
> the first item of
> [discussion #934](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/934).
> Until then, renaming a cable means editing each conductor by hand.

---

## 4. Practical notes

- **This changes many things at once with no fine-grained undo per item** —
  it's one bulk operation. Review the scope tree before committing.
- Because a blank field is a no-op, you can open the dialog, touch only the
  one property you care about, and everything else on every matched item is
  guaranteed untouched — safe to run broadly as long as you only fill in
  what you mean to change.
- **A conductor change reaches the wire's whole potential**, on every sheet,
  not only the matched wire — in the simple and the advanced mode alike. A
  terminal block with **Function separation** ticked stops it, except for
  *Voltage / Protocol*: a changed voltage still reaches the wires on the other
  side of such a terminal block, and nothing else does (see
  **[Conductors](conductors)**, *Potentials through a terminal block*; since
  [PR #1456](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1456)).
- This is a GUI-only feature; there's no CLI equivalent. For scripted bulk
  edits, see **[Automating QElectroTech](api_reference)** — editing the XML
  directly.

---

See also: **[Linking elements](element_linking)** ·
**[Variables & formulas](variables)**

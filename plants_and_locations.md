# Plants and locations

A project can say where each part of the installation is: a **plant** (the
`=` part of a designation, such as `=Factory`) and a **location** (the `+`
part, such as `+Cabinet 1`). QElectroTech keeps those names in several places.
This page covers the screen that lists them, the rename that changes all of
them at once, and the drop-down lists that stop the same place being spelled
two ways.

## The list

Open **Project → Plants and locations…** (needs an open project).

![The Plants and locations window: a table with one row per plant and location, and the buttons Refresh, Rename plant, Rename location and Close](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/plants-locations-dialog.png)

One row per plant and location the project uses:

| Column | Meaning |
|---|---|
| Plant, Location | the names, `(none)` when empty |
| Designation | how it starts in a label, for example `=Plant 1+Cabinet 1` |
| Symbols | symbols that are in that place |
| Folios | folios that are in that place |
| First folio | the number of the first folio in that place |

Double-click a row to go to its first folio. **Refresh** reads the project
again. The counts come from the project database.

## Renaming everywhere

Select a row, then **Rename plant…** or **Rename location…**. A row with no
plant, or no location, cannot be renamed.

The new name replaces the old one in every place the project stores it:

| Where | Changed |
|---|---|
| Each folio's title block | plant and location fields |
| Each structure box | its plant and location |
| Each symbol's own information | its plant and location |
| The project's defaults for new folios | plant and location in the default title block |
| Wire numbering | the counters kept for that plant, so its wire numbers carry on instead of starting again |

Names that are worked out from these (labels, wire text, designations) update
by themselves and are not touched.

- **One undo step.** Ctrl+Z puts every place back.
- **Folios are read first.** QElectroTech loads folios as you open them, so a
  progress window reads every folio before renaming. If one cannot be read,
  nothing is renamed.
- **Renaming onto a name that exists** asks first, because the two become one.
- **Both plants have wire numbers counted?** You choose: *The higher number of
  each*, *Those of* the new name, or *Those of* the old one.

There is no setting for this: nothing changes until you press a rename button.

## Copy plant

Select a plant row and press **Copy plant...**. QElectroTech asks for the name of
the copy, says how many folios will be copied, and copies every folio of that
plant, with everything on it, as a new plant placed after the plant's last
folio. **One Ctrl+Z removes the whole copy.**

![The Plants and locations window with the Copy plant question: 2 folio(s) of plant FACTORY will be copied as plant LINE3, labels are kept](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/plants-locations-copy-plant.png)

In the copy:

- The plant becomes the new name in the folio title block, in structure boxes,
  and in symbols that had the old plant typed in.
- Labels and wire numbers stay the same. The full designation differs by the
  plant (`=OLD-K1` and `=NEW-K1`); nothing is renumbered.
- A coil and its contacts, and pairs of folio report arrows, are linked to each
  other inside the copy, never to the originals. A contact or arrow whose
  partner is in another plant comes out unlinked and blank, as with **Duplicate
  folio**.
- Every copied item gets a new uuid. The new plant also gets the old plant's
  wire counters and each folio's own numbering settings, so new symbols and
  wires carry on after the copied numbers.

Limits: copying onto a plant name that already exists is refused. Symbols on
these folios that belong to another plant are copied unchanged, so they share
designations with the originals; the confirmation message says how many.
Cables and bridges are not copied. If a folio cannot be read, nothing is copied.

## Suggestions while you type

The plant and location fields offer the names the project already uses, so a
place is spelled the same way everywhere. Typing narrows the list (the text
can match anywhere in a name, in any letter case). You can always type
something new.

| Field | In |
|---|---|
| Plant, Location | folio properties (title block) |
| Plant (=), Location (+) | the structure box properties |
| plant, location | a symbol's information, for one symbol or several selected |

- The lists hold the plants and locations of symbols, folios and structure
  boxes. A plant only a structure box gives is offered too.
- In folio and structure box properties, the location list shows only the
  locations of the plant typed above it.
- A single symbol is not offered its own current name back.
- The lists are read when the window or panel opens. A change made elsewhere
  while it stays open shows the next time it opens.
- The symbol information panel does not narrow its location list to the plant
  typed there.

## See also

[Search & Replace](search_and_replace) · [Title block templates](title_blocks) ·
[Variables & formulas](variables) · [Auto-numbering](autonumbering) ·
[Designations and structure boxes](designations_and_structure_boxes) ·
[Revisions and document kinds](revisions_and_documents) ·
[Folio groups](folio_groups)

Changes: PRs [#1969](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1969) (list),
[#1974](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1974) (rename),
[#1981](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1981) (suggestions),
[#2009](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2009) (copy plant).

> Checked against build `b49ce16c4` on 2026-11-27 (by hand: the screenshots and menu paths in the sections added on 2026-11-27 were taken on that build; the other details of those sections read from source).

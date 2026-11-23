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
[Variables & formulas](variables) · [Auto-numbering](autonumbering)

Changes: PRs [#1969](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1969) (list),
[#1974](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1974) (rename),
[#1981](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1981) (suggestions).

# The one-file project: `.qetdb`

A `.qetdb` file is a whole QElectroTech project in **one SQLite file**: no XML,
no zip, nothing beside it. It is experimental and off by default, so the
format may still change. Keep a `.qet` or `.qetz` copy of any project that
matters. The other two formats are described in [Project files](project_files).

What the format adds over `.qet` and `.qetz`:

| Feature | Section |
|---|---|
| The whole project in one file | [1](#1-turning-it-on) |
| A history of saves: who saved, when, what changed | [2](#2-history-of-saves) |
| Damage inside the file is repaired when it opens | [3](#3-damage) |
| Bridges are not stored yet; a question is asked before they are left out | [4](#4-bridges-are-not-stored-yet) |
| Many projects read at once with SQL | [5](#5-reading-many-projects-with---query) |

---

## 1. Turning it on

Tick **Offer saving a project as one database file, .qetdb (experimental)**
under *Settings → General → Projects*. *Save As* then offers
**Project QElectroTech, one database file (\*.qetdb)** as a file type. The file open
dialog lists `.qetdb` next to `.qet` and `.qetz` whether or not the setting is
on, so a file someone sends you always opens.

Opening and saving a `.qetdb` was made faster in #1647, and a damaged one is
refused instead of being half-read (#1687).

---

## 2. History of saves

A `.qetdb` can keep, inside itself, one entry per save: who saved, when, and
what the save changed.

Open it from *Project → History of saves...*.

| Control | What it does |
|---|---|
| **Keep a history of saves in this file** | Switches the history on. Switched off, the history already recorded is deleted after a confirmation; this cannot be undone. |
| **Saves to keep** | The oldest saves are dropped at each save beyond this number. *all* keeps everything. |
| List: **No.**, **Saved**, **By**, **Changes** | One row per save. The first row of a project converted from `.qet` or `.qetz` reads *History started*. |
| **Open as it was** | Opens the project as it was after the selected save, read-only. |
| **Compare** | Shows what the selected save changed, or, with two saves selected, what changed between them. |

In a project that is not a `.qetdb` the dialog only says that a history is
kept only in a project saved as `.qetdb`.

### Giving a client a copy without the history

*File → Export for delivery...* writes a copy of the project without the
history of its saves, so a client does not receive the names and dates of every
save. The copy is made from the saved file: if the project has unsaved changes
you are asked whether to save first. The suggested name is
`<project> - delivery.qetdb`; the copy cannot overwrite the project's own file.
Only a `.qetdb` has a history to leave out, so for other formats the command
says so and does nothing.

---

## 3. Damage

A disk error, a USB stick pulled out or a sync tool can damage pages of a file.
A `.qetdb` carries enough to repair itself: such a file **opens as it was
saved**. If it cannot be repaired it is refused, and the dialogs of
[Saving safely](saving_safely) offer the previous version or what can be read.

---

## 4. Bridges are not stored yet

> **Status: pending.** Everything in this section describes
> [PR #1716](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1716),
> not yet merged. Nothing here works until that lands — check the PR
> before trying any of this against your own build. This section will drop
> this notice once it does.

A `.qetdb` does not store **bridges** yet (the lines drawn with *Edit → Add →
Draw a bridge*, see [Terminal strips](terminal_strips#drawing-a-bridge)). They
are kept in the `<bridges>` section of a normal `.qet` file only, so a project
saved as `.qetdb` would lose them. Rather than do that silently, QElectroTech
asks first:

![The question "Save as .qetdb?": 1 bridge(s) are drawn in this project, the .qetdb format does not store bridges yet, Save it as .qetdb anyway? with the buttons No and Yes](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/qetdb-bridges-question.png)

| | |
|---|---|
| **Title** | *Save as .qetdb?* |
| **Text** | *n bridge(s) are drawn in this project. The .qetdb format does not store bridges yet -- they are kept in the normal .qet format only. Save it as .qetdb anyway?* |
| **No** (the default) | Nothing is written. The project stays as it was: same file name, same title, no new *Recent* entry, and autosave keeps writing the old file. |
| **Yes** | The `.qetdb` is written **without** the bridges. |

The question is asked once, at the moment the `.qetdb` is written, whichever way
the save starts:

| You do | Asked? |
|---|---|
| *Save As* with a name ending in `.qetdb` (or the `.qetdb` file type), in a project that draws bridges | Yes, before the file name is taken over |
| *Save* (Ctrl+S) in a project that is already a `.qetdb` and now draws bridges | Yes |
| Closing such a project and answering *Save* | Yes |
| A project with no bridges, or a `.qet` / `.qetz` file | No |

To keep the bridges, save the project as `.qet` or `.qetz`. Storing them in the
`.qetdb` itself is not built.

---

## 5. Reading many projects with `--query`

`--query` runs one SQL `SELECT` on the project database of each project you
name, without opening a window:

```bash
qelectrotech --query "SELECT label, article FROM qet_devices" a.qet b.qetz c.qetdb
qelectrotech --query "SELECT label, article FROM qet_devices" a.qet b.qetz c.qetdb --json
```

* Every row is printed with the file it came from first: CSV by default, a JSON
  array of objects with `--json`.
* The query is read-only and must be a single `SELECT`, the same rule as
  `qet.query()` in [scripting](scripting).
* A `.qetdb` is read as it is, without opening the project. Setting
  `QET_QUERY_OPEN_PROJECT=1` opens it like the other formats instead.
* A file that cannot be opened or queried is reported on standard error, the
  others still run, and the exit code says whether any failed.

### The four views

Query these, not the tables behind them: their names and columns stay the same
between versions.

| View | One row per | Columns |
|---|---|---|
| `qet_folios` | folio | `folio_number`, `folio`, `title`, `author`, `plant`, `location`, `revision`, `date`, `filename`, `folio_uuid` |
| `qet_devices` | symbol | `folio_number`, `folio`, `position`, `label`, `plant`, `location`, `kind`, `sub_kind`, `function`, `description`, `designation`, `manufacturer`, `article`, `supplier`, `quantity`, `comment`, `symbol`, `device_uuid`, `folio_uuid` |
| `qet_wires` | wire | `folio_number`, `folio`, `wire_number`, `from_device`, `from_terminal`, `to_device`, `to_terminal`, the wire's properties, `wire_uuid`, `from_device_uuid`, `to_device_uuid` |
| `qet_links` | cross-reference | `link_kind` (`contact` or `report`), `device`, `folio_number`, `folio`, `position`, `linked_device`, `linked_folio_number`, `linked_folio`, `linked_position`, `device_uuid`, `linked_uuid` |

In `qet_devices`, `plant` and `location` fall back to the folio's when the
symbol has none of its own.

Example, the parts of every project in a folder, with the project each row came
from:

```bash
qelectrotech --query "SELECT label, manufacturer, article FROM qet_devices WHERE article <> ''" \
    plans/*.qet* --json > parts.json
```

---

## See also

* [Project files](project_files): `.qet` and `.qetz`
* [Saving safely](saving_safely): previous versions, locks, recovery
* [Project database](project_database)
* [Command line reference](cli_reference)

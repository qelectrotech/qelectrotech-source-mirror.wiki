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
| Bridges drawn over terminals | [4](#4-bridges) |
| Many projects read at once with SQL | [5](#5-reading-many-projects-with---query) |
| Blocks of a newer version kept, not dropped | [6](#6-blocks-this-version-does-not-know) |
| History, copies and repair from the command line | [7](#7-from-the-command-line) |

---

## 1. Turning it on

Tick **Offer saving a project as one database file, .qetdb (experimental)**
under *Settings → General → Projects*. *Save As* then offers
**Project QElectroTech, one database file (\*.qetdb)** as a file type. The file open
dialog lists `.qetdb` next to `.qet` and `.qetz` whether or not the setting is
on, so a file someone sends you always opens.

To make **Save As** start on `.qetdb` for a new project, choose **One database
file (.qetdb)** under **File type Save As starts on for a new project**, just
below that box. That choice is available only while the box is ticked; see
[Project files](project_files#the-file-type-save-as-starts-on).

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

## 4. Bridges

The bridges drawn over terminals (*Edit → Add → Draw a bridge*, see
[Terminal strips](terminal_strips#drawing-a-bridge)) are kept in a `.qetdb`
with the rest of the project: their colour, name, line width, limit, voltage
text, the terminals each one holds and the sections drawn on each sheet. They
are in the file's `bridge_value` table, one row per value, and come back when
the file opens. A bridge added, changed or deleted is written at the next save,
like a cable.

A `.qetdb` saved by a QElectroTech from before bridges were stored has none in
it, and opens as before. A `.qetdb` with bridges, saved again by one of those
older versions, loses them.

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

### The views

Query these, not the tables behind them: their names and columns stay the same
between versions. A later version only adds columns at the end.

| View | One row per | Columns |
|---|---|---|
| `qet_folios` | folio | `folio_number`, `folio`, `title`, `author`, `plant`, `location`, `revision`, `date`, `filename`, `folio_uuid`, `folio_group`, `folio_subgroup` |
| `qet_devices` | symbol | `folio_number`, `folio`, `position`, `label`, `plant`, `location`, `kind`, `sub_kind`, `function`, `description`, `designation`, `manufacturer`, `article`, `supplier`, `quantity`, `comment`, `symbol`, `device_uuid`, `folio_uuid`, `structure_id`, `model` |
| `qet_wires` | wire | `folio_number`, `folio`, `wire_number`, `from_device`, `from_terminal`, `to_device`, `to_terminal`, `colour`, `section`, `cable`, `bus`, `function`, `voltage`, `wire_uuid`, `from_device_uuid`, `to_device_uuid`, `from_structure_id`, `to_structure_id` |
| `qet_links` | cross-reference | `link_kind` (`contact` or `report`), `device`, `folio_number`, `folio`, `position`, `linked_device`, `linked_folio_number`, `linked_folio`, `linked_position`, `device_uuid`, `linked_uuid` |
| `qet_device_list` | device | `structure_id`, `plant`, `location`, `label`, `symbols`, `folios`, `folio_number`, `folio`, `position`, `articles`, `designation`, `description`, `head_uuid`, `model` |
| `qet_terminals` | terminal of a terminal strip | `strip_id`, `plant`, `location`, `strip`, `position`, `level`, `label`, `terminal_id`, `spare`, `folio_number`, `folio`, `element_uuid`, `strip_uuid`, `wires`, `connected_to` |
| `qet_cables` | cable | `structure_id`, `plant`, `location`, `designation`, `type`, `cores`, `drawn_cores`, `wired_cores`, `length`, `folios`, `folio_number`, `folio`, `cable_uuid`, `manufacturer`, `article` (the order number), `comment`, `cross_section`, `article_number`, `internal_number`, `supplier` |
| `qet_cable_cores` | core of a cable | `structure_id`, `plant`, `location`, `designation`, `position`, `core`, `wire_number`, `section`, `colour`, `from_structure_id`, `from_terminal`, `to_structure_id`, `to_terminal`, `folio_number`, `folio`, `cable_uuid`, `wire_uuid` |
| `qet_plc_io` | entry of a PLC's inputs and outputs table | `structure_id`, `plant`, `location`, `plc`, `article`, `entry`, `address`, `type`, `function`, `comment`, `plc_folio_number`, `folio_number`, `folio`, `position`, `plc_uuid`, `slave_uuid` |
| `qet_locations` | plant and location in use | `plant`, `location`, `structure_id`, `symbols`, `folios`, `first_folio_number`, `higher_plant`, `higher_location` |

* `plant` and `location` are a symbol's own, else those of the smallest
  structure box it is drawn in, else its folio's. The same rule gives the
  `structure_id` of `qet_devices`, `qet_device_list` and both ends of
  `qet_wires`, also for folios not opened yet. Without a structure box nothing
  differs from "the symbol's own, else its folio's".
* `structure_id` is the full reference designation, IEC 81346:
  `=plant+location-label` (for a cable, `-designation`). Each end of a wire has
  its own (`from_structure_id`, `to_structure_id`).
* `qet_device_list` counts a device once however many symbols draw it: a coil
  and its contacts are one device. `symbols` and `folios` say how many, and the
  `folio` and `position` are those of the coil, else of its first symbol.
* `qet_terminals` lists the terminals of each terminal strip in the order of the
  strip, `position` and `level` counted from 0 as the terminal strip editor
  shows them. `spare` is 1 for a terminal drawn on no folio. `wires` are the
  wire numbers on the terminal, `connected_to` what those wires reach.
* `qet_cables` counts the cores a cable's type has (`cores`), the ones drawn
  (`drawn_cores`) and the ones on a wire (`wired_cores`).
* `qet_cable_cores` lists every core of every cable, spare ones included (their
  wire columns empty), with the wire it is on and both its ends.
* `qet_locations` lists each plant and location of the project once, with the
  number of symbols in it (folio reports left out), the number of folios that
  show it and the first of them. A row with empty `plant` and `location` is
  what has neither. A folio counts under every place it shows, so do not add up
  `folios` over the rows. It is what the
  [Plants and locations](plants_and_locations) window reads; scripts and AI
  assistants can query it too.
* `qet_plc_io` lists every entry of a PLC's table, with the symbol linked to it
  where one is drawn (empty when none). `type` is `DI`, `DO`, `AI`, `AO`, `UI`
  or `UO`.

Example, the parts of every project in a folder, with the project each row came
from:

```bash
qelectrotech --query "SELECT label, manufacturer, article FROM qet_devices WHERE article <> ''" \
    plans/*.qet* --json > parts.json
```

The terminal list of one strip, in order:

```bash
qelectrotech --query "SELECT position, label, folio FROM qet_terminals WHERE strip = '-X1'" plan.qet
```

---

## 6. Blocks this version does not know

A project saved by a newer QElectroTech, or by a fork, can hold XML blocks this
version has never heard of, directly under the project or under a folio. They
are kept whole in a `foreign_block` table and written back at every save and
export, in `.qet`, `.qetz` and `.qetdb`, instead of being dropped. Nothing
changes for files without such blocks. Tags that earlier versions wrote and
later versions deliberately stopped writing (`defaultcoductor`, `autonum`) are
still dropped.

Added in #1724.

---

## 7. From the command line

Everything in sections 2 and 3 can also be done without opening a window,
for scripts, CI jobs and a file that will not open. The commands work on the
`.qetdb` file itself; none of them opens the project. Each one prints its usage
and exits with `2` when an argument is missing or is not a `.qetdb`, and exits
with `1` when the file cannot be read or written.

### The history

| Command | What it does |
|---|---|
| `qelectrotech --history <project.qetdb>` | Lists the saves the file keeps, one line per save |
| `qelectrotech --history-on <project.qetdb>` | Starts keeping a history of saves |
| `qelectrotech --history-off <project.qetdb>` | Stops keeping it, **and deletes the history already recorded**. There is no confirmation on the command line |
| `qelectrotech --history-keep <project.qetdb> <saves>` | Keeps only the last `<saves>` saves, the **Saves to keep** box of the dialog; `0` keeps them all |
| `qelectrotech --history-diff <project.qetdb> <revision> <later revision>` | What changed between two saves, by their numbers in `--history` |
| `qelectrotech --last-change <project.qetdb> <uuid>` | Which save last changed a symbol, a wire or a folio, named by its uuid. Prints `not changed by a save it keeps` when no save the history still has touched it |

```console
$ qelectrotech --history-on plant.qetdb
$ qelectrotech --history plant.qetdb
1  2026-12-05T04:39:16Z  user@qetbox  import
2  2026-12-05T04:39:17Z  user@qetbox  save: 1 symbol; 19 rows changed (element_placement 1, element_text_value 12, project_setting 6)
3  2026-12-05T04:39:18Z  user@qetbox  save: 1 symbol; 2 rows changed (element 1, element_placement 1)
$ qelectrotech --history-diff plant.qetdb 1 2
1 to 2: 1 symbol; 19 rows changed (element_placement 1, element_text_value 12, project_setting 6)
symbol {54b23427-bf1c-44a0-b080-784ee367a5ce}: changed
$ qelectrotech --last-change plant.qetdb '{54b23427-bf1c-44a0-b080-784ee367a5ce}'
3  2026-12-05T04:39:18Z  user@qetbox  changed
```

Each line is the save's number, when it was made (UTC), who made it on which
computer, and what it changed. Give `--last-change` the uuid **with its
braces**, as `--history-diff` prints it: without them nothing matches and it
answers `not changed by a save it keeps`. A file that keeps no history
answers `it keeps no history` and exits with `1`.

A uuid to give `--last-change` comes from [`--query`](#5-reading-many-projects-with---query)
or from a script's `qet.elementUuids()` / `qet.conductorUuids()`.

### Copies: an old revision, or one for a client

| Command | What it writes |
|---|---|
| `qelectrotech --revision <project.qetdb> <number> <output.qetdb>` | The project as it was after save `<number>`, the same as **Open as it was** in the dialog, but as a file you keep |
| `qelectrotech --export-delivery <project.qetdb> <output.qetdb>` | A copy without the history, the same as *File → Export for delivery...* |
| `qelectrotech --resave <project> <output.qetdb>` | Any project (`.qet`, `.qetz` or `.qetdb`) written as a `.qetdb`, whether or not the setting of section 1 is ticked |

`--revision` also says whether the copy's content matches the digest recorded
when that save was made:

```console
$ qelectrotech --revision plant.qetdb 2 plant-rev2.qetdb
Revision 2 written to plant-rev2.qetdb; content digest the one it was saved with
```

*differs from the one it was saved with* in its place means the copy is not
exactly what that save recorded: compare it before relying on it.

Going the other way, `--resave project.qetdb project.qet` writes a `.qet` (or
a `.qetz` when the output name ends in `.qetz`), for a tool that reads only
XML.

### Repair

Section 3 says a damaged `.qetdb` is repaired when it opens. `--qetdb-repair`
does the same to a **new file**, leaving the damaged one untouched, and says
what it found:

```bash
qelectrotech --qetdb-repair <damaged.qetdb> <repaired.qetdb> [--back-to-save]
```

```console
$ qelectrotech --qetdb-repair plant.qetdb plant-repaired.qetdb
repair data: yes
damaged pages: 1
written: plant-repaired.qetdb (repaired)
```

The output must be a different file from the input. What each line means:

| Line | Meaning |
|---|---|
| `repair data: yes` / `none` | whether the file carries the data a repair needs; `yes, read from its pages` when that data had to be found by reading the pages themselves |
| `damaged pages: <n>` | pages that did not match their repair data |
| `header rebuilt` | the file's first page was rebuilt |
| `its repair data was damaged: written again` | the repair data itself was damaged and has been recomputed |
| `groups beyond repair: <n>` | parts too damaged to rebuild; the file is not written |
| `another program changed it since its save` | the content is not damage but an outside edit (next section) |
| `written: <file> (repaired)` / `(nothing to repair)` / `(back to the saved state)` | what was written |

| Exit code | Meaning |
|---|---|
| `0` | a sound file was written |
| `1` | it cannot be repaired; nothing written |
| `2` | wrong arguments, or the output is the input itself |
| `3` | another program changed the file; nothing written unless `--back-to-save` is given, which writes it as QElectroTech last saved it |

### A file another program changed

If a program other than QElectroTech changed the database (an SQL tool, a
script), the content no longer matches what QElectroTech saved. Opening it in
the window asks **Open it with its changes** or, when the file's repair data
allows it, **Go back to the saved state** (see
[Saving safely](saving_safely#2-a-damaged-project)). Neither writes the file;
only your next save does.

A command-line run cannot ask, so the answer is given in the environment:

```bash
QET_QETDB_OUTSIDE_EDIT=keep qelectrotech --resave edited.qetdb with-changes.qet
QET_QETDB_OUTSIDE_EDIT=back qelectrotech --resave edited.qetdb as-saved.qet
```

`keep` opens it with the changes, `back` as QElectroTech saved it, rebuilt
from its repair data. Without the variable, such a file is refused:

```console
$ qelectrotech --resave edited.qetdb out.qet
Unable to read edited.qetdb : its content is not what QElectroTech saved: it is damaged, or another program changed it
```

`--qetdb-repair` sees the same file the same way: without `--back-to-save` it
says `another program changed it since its save`, writes nothing and exits
with `3`; with it, it writes the file as QElectroTech last saved it.

To change a `.qetdb` with SQL yourself: close the project in QElectroTech,
work on a copy, finish your transaction, then open the copy and choose. Prefer
a [script](scripting) or [`qet_edit`](mcp_server) for ordinary changes: they
keep the links between symbols, terminals and wires that a hand-written
`UPDATE` can break.

---

## See also

* [Project files](project_files): `.qet` and `.qetz`
* [Saving safely](saving_safely): previous versions, locks, recovery
* [Project database](project_database)
* [Command line reference](cli_reference)

> Checked against build `5e424a6f0` on 2026-12-25 (upstream master; the columns of `qet_cables` only, read from source, `projectdatabase.cpp`).
> Checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: the **File type Save As starts on for a new project** paragraph in section 1: list seen by hand, the dependence on the `.qetdb` box read from `generalconfigurationpage.cpp`; the rest of the page not re-run.
> Checked against build `7d5728e20` on 2026-12-05 (by hand: every command of section 7 run on that build, on `examples/industrial.qet` saved as `.qetdb`, a copy with damaged pages and a copy changed with SQL; the output shown is from those runs). Sections 1-6: checked against build `b49ce16c4` on 2026-11-27 (read from source).

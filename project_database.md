# The project database

QElectroTech builds an SQLite database of every project you open. Since
October 2026 there are two databases with "project" in their name, and it is
worth being precise about which is which:

| | The working database (this page) | `project.sqlite` inside a `.qetz` |
|---|---|---|
| Where | in memory, while the project is open | in the project file |
| Built from | the project file, every time it is opened | written on every save |
| Holds | everything the reports need: symbols, terminals, wires, links, folio title blocks, shapes, texts, pictures, plus four views | the project's engineering data only, each fact once |
| Read by | parts lists, summary tables, the wiring list, `--export-bom`, `--export-wiring`, scripts' `qet.query()` | QElectroTech, when it opens the file; any SQLite tool |
| Written to disk | never (except by an explicit export, §6) | yes |

> **The working database is still built, not stored.** It is filled from the
> project file every time the project is opened and dropped when it closes.
> What changed is the file: a `.qetz` keeps the engineering data in its own
> database, and the working database is filled from that. The `.qetz`, its
> database and how to read it are on **[Project files](project_files)**.

Since lazy folios
([PR #1468](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1468),
merged 13 October 2026) the working database is also **where an open
project keeps its engineering data**: a symbol's information, a folio's
title block and a wire's properties are stored in it, and the symbols,
folios and wires read them from there. That is what lets QElectroTech number,
list and edit a folio it has not built yet (§2).

Source: `sources/dataBase/projectdatabase.{h,cpp}`.

---

## 1. Why it exists

Answering "list every component in this project, with manufacturer references,
grouped by sheet" from a graphics scene means walking thousands of
`QGraphicsItem`s and comparing strings. Answering it from a table is a `SELECT`.

So QET keeps the *same* information in a second shape, one that is good at
queries, and uses it for the things that are naturally queries:

| Consumer | What it reads |
|---|---|
| Nomenclature / BOM tables placed on a sheet | `element_nomenclature_view`, via `ProjectDBModel` |
| The nomenclature query builder | any of the views, assembled in `ElementQueryWidget` |
| Wiring list dialog | `wiring_list_view` |
| `--export-bom` (CLI) | `element_nomenclature_view` |
| `--export-wiring` (CLI) | `wiring_list_view` |
| Sheet summary tables | `project_summary_view` |
| Scripting's `qet.query()` | any table or view |

Every one of them is a *report*: it reads the database and never writes it.

---

## 2. Lifecycle

```
QETProject constructed
    └── projectDataBase constructed  →  createDataBase()
                                         ├── open an anonymous SQLite connection
                                         ├── CREATE TABLE × 13, CREATE VIEW × 4
                                         └── updateDB()
project file read (.qet, or .qetz put back together from its parts)
    └── symbol information, title blocks and wire properties filled
        from the document, before any folio is built
    └── updateDB()   ← full repopulate, once, after everything is loaded
                       (read from the document since PR #1142, see below)
user edits the diagram
    └── addElement / removeElement / elementInfoChanged
        addDiagram  / removeDiagram / diagramInfoChanged / diagramOrderChanged
        addConductor/ removeConductor / updateConductor
        drawingItemChanged / drawingItemDestroyed            ← incremental
project closed
    └── database discarded
```

`QSqlDatabase::addDatabase("QSQLITE", …)` is called **without**
`setDatabaseName()`, so there is no file on disk for the connection to point
at. During load the database's signals are blocked and a single `updateDB()`
runs at the end, rather than one insert per object as the scene is built.

Three PRAGMAs are set immediately after opening — `temp_store = MEMORY`,
`journal_mode = MEMORY`, `synchronous = OFF`. Those settings would be reckless
for a database you cared about keeping. They are correct here because what
lasts is the project file: the working database is rebuilt from it on the
next open.

`QETProject::readProjectXml()` logs how long each load phase took, the database
rebuild among them, so the cost on a given project can be read straight from
the console output rather than guessed at.

### Filled from the file, not from the built sheets

Since [PR #1142](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1142) (merged 2026-09-29), the full fill at load reads the
`.qet` document instead of walking the sheets QElectroTech has built. The
tables hold the same rows either way — a test fills them both ways on all 24
shipped examples and requires identical results — but the database no longer
needs every sheet built before it can say what is on them. That is the first
step towards opening a big project without building every sheet up front
(discussion [#1141](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/1141)).

- **Labels from formulas** are computed from the document too. The file keeps
  the last computed value, which can be stale (`K%total-%id` saved as `K1-1`,
  shown as `K3-1`), so the formula is evaluated again rather than the saved
  text trusted.
- **A file that lacks something the fill needs** — older files without saved
  uuids, or wires with a frozen formula text — falls back to the old way and
  says why in the log.
- `QET_DATABASE_FROM_FOLIOS=1` in the environment forces the old way.
- **Not moved:** shapes, free texts and pictures still come from the built
  sheets (text sizes need fonts).

### Folios not built yet

This is what made **lazy folios** possible
([PR #1468](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1468),
on by default since #1472): a project whose file can fill the database opens
without building its folios, and builds each one when it is first shown —
see **[Project files](project_files)** §6. While some folios are not built:

- numbering, the searches for symbols to link, the list of unused symbols,
  the wiring list export, and changing a symbol's information or a folio's
  title, author or revision work from the database;
- a query that names `shape`, `independent_text`, `image` or
  `drawing_item_view` builds every folio first, because those rows need the
  built items, and so does exporting the database (§6);
- a file that cannot fill the database from the document builds every folio
  as it opens, and the log says why (*Project opened with every folio
  built: a folio has no saved uuid*).

### Kept current while you edit

The tables follow your edits one by one. Since
[PR #1445](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1445)
(merged 10 October 2026) that includes three edits that used to leave rows
out of date until the next full rebuild: adding, removing or moving a folio
(later folios kept their old position), moving a symbol (`element.pos` kept
the first cell), and deleting a wire (its terminals stayed in the terminal
table). Parts lists, the wiring list and the exports always rebuilt before
reading and saw no change; scripts and tables placed on folios now get
current rows. Labels and wire numbers made from folio formulas (`%id`) are
still only updated when the project is opened again.

---

## 3. Schema

Thirteen tables:

| Table | Key | Notes |
|---|---|---|
| `diagram` | `uuid` | plus `pos`, the sheet order |
| `element` | `uuid` | `diagram_uuid`, `pos`, `type`, `sub_type`, `group_uuid` (the item group it is in), `definition` (the symbol file it uses), `sequence` (its sequential numbers) |
| `diagram_info` | `diagram_uuid` | one column per `QETInformation::diagramInfoKeys()` — 9 today |
| `element_info` | `element_uuid` | one column per `QETInformation::elementInfoKeys()` — 57 today |
| `element_information` | (`element_uuid`, `ord`) | every piece of a symbol's information, in order: `name`, `value`, `show` |
| `folio_titleblock` | (`diagram_uuid`, `ord`) | every title block property of a folio, then its custom fields as `custom:<name>`: `name`, `value`, `show` |
| `conductor_properties` | (`conductor_uuid`, `name`) | a wire's properties as its saved attributes |
| `link` | (`element_uuid`, `linked_uuid`) | cross-reference links, see below |
| `terminal` | **(`uuid`, `element_uuid`)** | see §4 |
| `conductor` | `uuid` | both endpoints as (terminal uuid, element uuid) pairs |
| `shape` | `uuid` | lines, rectangles, ellipses, polygons: `type`, `color`, `fill` |
| `independent_text` | `uuid` | free texts on a sheet: `text`, `rotation` |
| `image` | `uuid` | pictures: `pixel_width`, `pixel_height` of the source image |

`element_info` and `element_information` look alike but do different jobs.
`element_info` has one column per known key, is rebuilt in full and is what
the views read. `element_information`, `folio_titleblock` and
`conductor_properties` are the stores an open project keeps its data in
(added with lazy folios, #1468): they hold every key, including ones
QElectroTech has no column for, and they change with each edit.

### The link table

Added in [PR #1442](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1442)
(merged 10 October 2026): one row for each symbol and each symbol it is
linked to — a coil and each of its contacts, a pair of folio report arrows —
**from both sides**, so a coil with three contacts gives six rows.
`group_index` is the contact group the coil uses for that contact (empty when
none is assigned). It is filled from the file like the other tables, and a
link made or undone later is written on the next read.

```sql
-- where each coil's contacts are: the contact's sheet (diagram.pos) and cell
SELECT k.label AS coil, d.pos AS sheet_pos, e.pos AS cell
  FROM link l
  JOIN element c      ON c.uuid = l.element_uuid
  JOIN element_info k ON k.element_uuid = c.uuid
  JOIN element e      ON e.uuid = l.linked_uuid
  JOIN diagram d      ON d.uuid = e.diagram_uuid
 WHERE c.type = 'master'
 ORDER BY coil, sheet_pos, cell;
```

A contact's own `label` in `element_info` is often empty (it is in every
contact of the `industrial.qet` example), so start from the coil, as here.

The last three share their first columns: `uuid`, `diagram_uuid`, `pos` (the
sheet cell of the item's top-left corner, as for `element`), and `x`, `y`,
`width`, `height`, the item's bounding box on the sheet. They follow edits as
they happen, like the element and conductor tables.

Four views: `element_nomenclature_view`, `project_summary_view`,
`wiring_list_view`, and `drawing_item_view`, which lists shapes, texts and
pictures together with a `kind` column (`shape`, `text`, `image`) and the
sheet's position in the project as `folio`:

```sql
SELECT kind, folio, pos, description FROM drawing_item_view ORDER BY folio, pos;
```

Note what the column lists mean: **the schema is generated from
`elementInfoKeys()` at runtime.** Adding an element information field adds a
column automatically, with no migration and no schema version — because there
is no existing database to migrate. The database inside a `.qetz` is the
opposite: it has a format number and version rules, described on
**[Project files](project_files)**.

### The filter lives in the view, not the table

`element` holds **every** element type, slaves and sheet reports included.
Restricting to "things a parts list should mention"
(`type IN ('simple','terminal','master','thumbnail')`) happens inside
`element_nomenclature_view`.

This was not always so, and the reason it changed is instructive: with the
filter in the table, a slave element (a relay contact) was absent from the
database entirely, so anything *else* reading the table — the wiring list, for
instance — silently lost every conductor that ended on a relay contact. A
nomenclature's opinion about what counts as a line item does not belong in the
project's model of itself.

### Queries are read-only

The SQL box of a nomenclature table, queries saved in a project and
scripting's `qet.query()` run with SQLite's `query_only` setting on, so a
statement that would write (`INSERT`, `UPDATE`, `DROP`…) is refused.

Development builds from 26–27 September 2026, between
[PR #1046](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1046)
and its fix in
[PR #1066](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1066),
had a side effect: a query whose rows came back unsorted — a `UNION ALL`
without `ORDER BY`, as `drawing_item_view` is — returned only its **first
row**, with no error. If such a build gives you one row where you expect many,
add an `ORDER BY`.

---

## 4. Identity, and why terminals were hard

Rows need stable keys. Elements and diagrams have real UUIDs, so they are
fine. So do conductors drawn or saved by a recent QElectroTech. Items saved
by an older version, without a `uuid`, get one worked out when the project
opens, the same every time, and saved from then on:

- A symbol gets one from its type, its position on the sheet and its
  rotation
  ([PR #1105](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1105)).
- A wire gets one from **what it connects** — the symbol and terminal at
  each end — never from its place in the file or its sheet's number, so
  inserting or moving a sheet does not change it. Once saved, reconnecting
  the wire keeps it
  ([PR #1107](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1107)).
  A worked-out uuid is never one the file already carries.
- Shapes, free texts and pictures on a sheet, and the parts drawn inside a
  symbol, get one from their sheet, their kind and their order in the file.
  Paste and sheet duplication give the copies new ids. Older versions of
  QElectroTech open such files and drop the attribute when they save.

### Terminals

A terminal's `uuid` belongs to the symbol's *definition*: it identifies a
terminal position in a symbol — "the top terminal of a contactor" — and is
therefore **identical across every placed instance of that symbol**. So a
terminal instance is only unique as the pair **(`uuid`, `element_uuid`)**,
which is why that pair, not `uuid` alone, is the terminal table's primary key
and what the conductor table's foreign keys reference.

Besides its `name`, each row has a `terminal_index`: the terminal's number in
its symbol, counted from 0, top to bottom and then left to right — the number
a **[script](scripting)**'s `addConductor()` takes. It is empty when two
terminals of one symbol sit at the same point, where that order is not
defined. `wiring_list_view` carries the index and uuid of both ends
(`from_terminal_index`, `from_terminal_uuid`, `to_terminal_index`,
`to_terminal_uuid`), and so does `--export-wiring`
([PR #1248](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1248)):
most shipped symbols leave their terminals unnamed, and these say which
terminal each end of a wire is on all the same.

The collection's symbols have carried terminal uuids since 2024, but each
project keeps its own copy of every symbol it uses, and older projects keep
the copy they were drawn with: in the 24 example projects, 706 of the 900
stored symbols had no terminal uuid. How that is handled:

- `Terminal::stableUuid()` gives a terminal without a uuid an identity
  derived as a UUID v5 from its position and orientation inside its symbol —
  the same basis the project format uses to match a conductor back to a
  terminal. Names are deliberately left out: QElectroTech rewrites a
  terminal named `_` as unnamed, and the identity would change on the first
  resave.
- Since
  [PR #1118](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1118),
  opening a project gives every terminal of its stored symbols that has no
  uuid **that same value**, and saving writes it. Nothing keyed on terminals
  changes: the terminal table and the wire uuids above were already using
  it. A second terminal at the same point of a symbol gets its own value
  instead of sharing the first one's. The first save of an older project
  rewrites its wires in the form that names terminals by uuid, which
  QElectroTech has read since 0.8.0.
- A wire saved against a terminal uuid is reattached on opening to a
  terminal with that uuid. Replacing a project's copy of a symbol ("Overwrite
  the already integrated element", when placing a changed version) keeps the old
  terminal uuids for terminals at the same place
  ([PR #1116](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1116)),
  and a wire that still cannot be reattached is listed in a warning when the
  project opens, instead of disappearing silently.
- Since
  [PR #1122](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1122),
  the symbol editor gives the terminals of an old symbol file the same
  worked-out uuids when it opens it, instead of random ones, so every copy
  of that symbol agrees with the projects that use it. The collection's
  last three symbols without terminal uuids got these values too
  ([elements #83](https://github.com/qelectrotech/qelectrotech-elements/pull/83)).

`projectDataBase::excludedConductorCount()` reports how many conductors could
not be keyed at all, counted from the live scene rather than the database —
"precisely because the database is where these conductors are *not*". That is
what lets a wiring list say "N wires are missing, and here is why" instead of
presenting a short list as if it were complete.

**This was the constraint on persisting anything.** While the database is
derived, a terminal whose identity is guessed from geometry costs a cache
miss; kept on disk, a guess moves whenever the terminal does. Writing the
identity into the project (#1118) turned the guess into a fact the file
keeps. The `.qetz` database keys its rows the same way: by each item's own
uuid, never by its position.

---

## 5. What follows from "built on open"

| Because the working database is built on open… | …this is true |
|---|---|
| Rebuilt on every open | No schema version, no migrations |
| Never written to the project file | A wrong row costs nothing — reopen and it is gone |
| The file is what lasts | Only what a save writes into the file (`.qet` XML, or the `.qetz` folio files and `project.sqlite`) is there next time |
| Discarded on close | `synchronous = OFF` and friends are safe |
| Lives in one process | It is not shared, not concurrent, and not a multi-user store |

And the flip side, equally true:

| Because it is built on open… | …this is also true |
|---|---|
| Nothing survives close but what is saved | Anything the file format cannot hold is lost |
| Two people opening one file get two databases | It is not a shared store; the `.qetz` is still one file one person saves |

---

## 6. Seeing it for yourself

Builds compiled with `QET_EXPORT_PROJECT_DB` get a menu entry, **Project →
Export the internal project database**, which copies the working database to
a `.sqlite` file using SQLite's backup API. It builds every folio first. The CMake option defaults to `OFF`, but the
official Windows, macOS, Flatpak and Snap packaging all turn it **ON** — so on
a released build the entry is normally there.

The exported file is a **snapshot for inspection**. Editing it changes nothing:
nothing ever reads it back. It is not the same as the `project.sqlite` inside
a `.qetz`, which has other tables and no views; to read that one, unzip it —
see **[Project files](project_files)** §5.

```bash
sqlite3 myproject.sqlite ".schema"
sqlite3 myproject.sqlite "SELECT label, designation FROM element_nomenclature_view LIMIT 20;"
```

---

## 7. What it is not

It is not the project file, not a shared database a team connects to, and not
the component-database-plus-drawing-view architecture of tools like EPLAN. The
working database lives as long as the window is open; a `.qetz` is still one
file that one person opens and saves.

A rule of thumb for anyone adding features: **when you add data a project
keeps, add it to both the file and the database.** State only the file knows
leaves the reports incomplete and forces folios to be built to answer; state
only the working database knows is lost when the project closes. The
direction behind this is on the [Vision](vision) page and the
[Development Roadmap](development_roadmap).

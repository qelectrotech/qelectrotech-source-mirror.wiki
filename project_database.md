# The project database

QElectroTech builds an SQLite database of every project you open. It is worth
being precise about what that database is, because the name invites an
assumption that is not true:

> **The project database is a derived, in-memory cache.** It is rebuilt from
> the `.qet` XML every time the project is opened, and it is never written back
> to the project file. The XML is the only thing that persists.

Everything else on this page follows from that one sentence.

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

None of these are storage. Every one of them is a *report* about data that
already exists in the XML.

---

## 2. Lifecycle

```
QETProject constructed
    └── projectDataBase constructed  →  createDataBase()
                                         ├── open an anonymous SQLite connection
                                         ├── CREATE TABLE × 9, CREATE VIEW × 4
                                         └── updateDB()
project XML read
    └── updateDB()   ← full repopulate, once, after everything is loaded
                       (read from the .qet document since PR #1142, see below)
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
for a database you cared about keeping. They are correct here precisely because
losing the whole thing costs nothing: it is rebuilt on the next open.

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
- **Not moved yet:** shapes, free texts and pictures still come from the built
  sheets (text sizes need fonts). Opening is not faster yet.

The incremental updates while you edit are unchanged.

---

## 3. Schema

Nine tables:

| Table | Key | Notes |
|---|---|---|
| `diagram` | `uuid` | plus `pos`, the sheet order |
| `element` | `uuid` | `diagram_uuid`, `pos`, `type`, `sub_type` |
| `diagram_info` | `diagram_uuid` | one column per `QETInformation::diagramInfoKeys()` — 9 today |
| `element_info` | `element_uuid` | one column per `QETInformation::elementInfoKeys()` — 57 today |
| `terminal` | **(`uuid`, `element_uuid`)** | see §4 |
| `conductor` | `uuid` | both endpoints as (terminal uuid, element uuid) pairs |
| `shape` | `uuid` | lines, rectangles, ellipses, polygons: `type`, `color`, `fill` |
| `independent_text` | `uuid` | free texts on a sheet: `text`, `rotation` |
| `image` | `uuid` | pictures: `pixel_width`, `pixel_height` of the source image |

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
is no existing database to migrate. This is the single biggest practical
consequence of the cache being derived.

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

**This was the constraint on any future persistence work.** While the
database is derived, a terminal whose identity is guessed from geometry costs
a cache miss; kept on disk, a guess moves whenever the terminal does. Writing
the identity into the project (#1118) turns the guess into a fact the file
keeps, which is what persisting anything keyed on terminals needs.

---

## 5. What follows from "derived"

| Because it is derived… | …this is true |
|---|---|
| Rebuilt on every open | No schema version, no migrations, ever |
| Never written to `.qet` | A wrong row costs nothing — reopen and it is gone |
| XML is authoritative | The database cannot disagree with the drawing; if it does, the database is wrong |
| Discarded on close | `synchronous = OFF` and friends are safe |
| Lives in one process | It is not shared, not concurrent, and not a multi-user store |

And the flip side, equally true:

| Because it is derived… | …this is also true |
|---|---|
| Nothing survives close | Anything the database alone knows is lost |
| Rebuilt in full on open | Opening cost grows with project size |
| Not in the file | Two people cannot query the same project database |

---

## 6. Seeing it for yourself

Builds compiled with `QET_EXPORT_PROJECT_DB` get a menu entry, *Export the
project's internal database*, which copies the live database to a `.sqlite`
file using SQLite's backup API. The CMake option defaults to `OFF`, but the
official Windows, macOS, Flatpak and Snap packaging all turn it **ON** — so on
a released build the entry is normally there.

The exported file is a **snapshot for inspection**. Editing it changes nothing:
nothing ever reads it back.

```bash
sqlite3 myproject.sqlite ".schema"
sqlite3 myproject.sqlite "SELECT label, designation FROM element_nomenclature_view LIMIT 20;"
```

---

## 7. What it is not

It is not the project file, not a shared database a team connects to, and not
the component-database-plus-drawing-view architecture of tools like EPLAN. A
project is still one XML file; the database is a query index over it that lives
as long as the window is open.

Whether it *should* stay that way is a live question — see the
[Vision](vision) page and the
[Development Roadmap](development_roadmap). Any move toward persisting it is a
change to the file format, with the terminal-identity problem in §4 as its
first real obstacle.

Until such a decision is taken, there is a rule of thumb worth following when
adding features: **do not create state that only the XML knows about, and do
not create state that only the database knows about.** The first makes the
cache incomplete; the second cannot survive a close.

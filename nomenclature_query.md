# Building a custom nomenclature or summary table

Nomenclature (BOM) and folio-summary tables placed on a folio aren't fixed
layouts — each one is backed by a query you build interactively, over the
same views **[The project database](project_database)** documents.

Source: `sources/dataBase/ui/elementquerywidget.{cpp,h}` (nomenclature),
`sources/dataBase/ui/summaryquerywidget.{cpp,h}` (folio summary), wired into
a table's properties via `projectdbmodelpropertieswidget.cpp`.

---

## 1. Two builders, two views

| Widget | Queries | Table it configures |
|---|---|---|
| `ElementQueryWidget` | `element_nomenclature_view` | nomenclature / BOM |
| `SummaryQueryWidget` | `project_summary_view` | folio summary |

Both work the same way: pick columns, order them, optionally filter and
group, and the widget assembles the `SELECT` for you.

---

## 2. Picking and ordering columns

A two-list layout: available columns on one side, chosen columns on the
other. Double-click (or the Add button) moves a column across; **Up/Down**
buttons reorder the chosen list, which is also the column order the
finished table renders in.

---

## 3. Filtering

Select a chosen column and set a filter on it. Seven modes:

| Filter | SQL it builds |
|---|---|
| No filter | (column ignored for filtering) |
| Not empty | `column != ''` |
| Empty | `column IS NULL OR column = ''` |
| Contains | `column LIKE '%value%'` |
| Does not contain | `column NOT LIKE '%value%'` |
| Is equal | `column = 'value'` |
| Is not equal | `column != 'value'` |

The first two need no value and disable the text box; the rest take one.

---

## 4. Grouping, counting, and dropping to raw SQL

- **Group by** a column, to roll up rows — e.g. one row per manufacturer
  reference instead of one per element.
- **Count** — a running total alongside the grouping.
- **Edit SQL query** — a checkbox that hands you the generated `SELECT`
  directly for hand-editing. This is the escape hatch for anything the
  column/filter builder can't express; once you've edited it by hand, the
  widget is just showing you raw SQL, not trying to keep the two in sync.

---

## 5. Saving a configuration for reuse

Give the current column/filter/group setup a name and save it; load it back
later rather than rebuilding a report from scratch every time. Handy for a
BOM layout you use across many projects.

---

## 6. What this is not

- **Not a general SQL client.** It only ever queries the one view it's
  bound to (`element_nomenclature_view` or `project_summary_view`) — you
  can't join in arbitrary tables, even with "Edit SQL query" turned on;
  you're editing the `SELECT`/`WHERE` shape, not the `FROM`.
- **Not live outside the app.** Like the rest of the project database, this
  queries the in-memory cache — see
  **[The project database](project_database)** for what that means and
  doesn't mean.
- **Not the same as `--export-bom`.** The CLI export reads the same view but
  with its own fixed column set — see
  **[Automating QElectroTech](api_reference)**. This widget is for a table
  rendered *on* a folio, and its column choices don't affect the CLI
  export or vice versa.

---

See also: **[The project database](project_database)** ·
**[Automating QElectroTech](api_reference)**

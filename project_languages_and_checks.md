# Project languages, cell numbering and duplicate checks

Three project-level features added between 15 October and 1 November 2026.

| Feature | Section |
|---|---|
| Show a project in several languages | [1](#1-project-languages) |
| Choose which corner the cells are counted from | [2](#2-order-of-columns-and-rows) |
| Find labels used twice | [3](#3-finding-duplicate-signals-and-components) |

---

## 1. Project languages

*Project → Project languages...* opens **Project languages**. You add
languages to a project, collect the words drawn in it, type (or import) the
translation of each, and show a folio in any of them. **The folios keep their
own text; only what is shown and printed changes.**

| Control | Does |
|---|---|
| **Show the folios in** | Chooses the language displayed. The source language is listed as `<code> (as drawn)`. |
| **Add language...** | Asks for a language code such as `de`, `fr` or `pt-BR`. A code that is unusable or already there is refused. |
| **Remove language** | Removes the language of the selected column and all its words, after a confirmation. |
| **Collect texts of the project** | Adds every text of the project to the table that is not there yet, and says how many were new. |
| **Add text...** | Adds a text that is not collected, such as a column title of a table. |
| **Export CSV...** | Writes the table to a CSV file for a translator. |
| **Import CSV...** | Reads the translations back and says how many were imported. |

The table's first column, **Text as drawn**, is the key; there is one further
column per language. Table headings and table cells are translated too.

A workflow that works:

1. *Add language...* `de`.
2. *Collect texts of the project*, then *Add text...* for table column titles.
3. *Export CSV...*, send it to the translator, *Import CSV...* the result.
4. Choose `de` under **Show the folios in**.

---

## 2. Order of columns and rows

In the project's own properties, **Origin (of a coordinate system)** chooses
the corner the cells are counted from: **Top-Left** (the default), **Top-Right**,
**Bottom-Left** or **Bottom-Right**. Column numbers and row letters on the
border follow it, and so do the **cross-references** and *Jump to cell*, which
use the same count. This replaces the old reverse column / row switches.

---

## 3. Finding duplicate signals and components

*Project → Find duplicate signals and components...* reads every folio and
lists each label used more than once.

* **Duplicate signal: `<label>`** and **Duplicate component: `<label>`** are
  the groups; under each, one row per occurrence with its sheet and its x, y
  position.
* Click an occurrence to **select it and show it on its sheet**.
* Occurrences in one group belong to one signal; the group is shown as *Group n*.
* **Case-sensitive comparison**: unticked, labels that differ only in case, such
  as `K1` and `k1`, count as duplicates.
* **Refresh** after editing the project. The dialog says *No duplicate signals
  or components found.* when the project is clean.

The `qet` MCP server counts duplicate labels **per plant and location**. See [MCP server](mcp_server).

---

## See also

* [Navigating folios](navigating_folios)
* [Title blocks](title_blocks)
* [Languages of QElectroTech](languages)
* [Search and replace](search_and_replace)

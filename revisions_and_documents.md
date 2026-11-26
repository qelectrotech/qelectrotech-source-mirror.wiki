# Revisions, document kinds and drawing standard

Three project-level settings that describe the documents rather than the
drawing: what kind of document each folio is, the project's revision history,
and the standard the project is drawn to. None of them changes an existing
project; each is saved only when you use it, so a project that does not use
them saves as before, and an older QElectroTech opens the file and skips them.

## 1. Document kind and the sheet's full name

A folio can say what kind of document it is, as an IEC 61355 code such as `FS`.
Type it in the folio properties under **Document kind (&):**. The field is free
text: no code list is offered.

| Where | What |
|---|---|
| Title blocks | `%{document_kind}`, the kind |
| Title blocks | `%{folio_designation}`, the sheet's full name |
| `qet_folios` view | `document_kind` (empty text for none) and `folio_designation`, the last two columns |

The full name is worked out from the folio's plant, location, document kind and
its number in the project: `=FACTORY+CP1&EFS/3`. A part that is empty is left
out (`+CP2/3`, `/4`). A part typed with its sign (`=FACTORY`, `&FS`) keeps one
sign. The name is never saved. The `&` is only in the sheet's name: device
designations and cross-references are unchanged. The `==` and `++` levels are
not part of it.

Saved as the title block attribute `document_kind`; in a `.qetdb` as one more
`folio_titleblock` row.

Added in #1996, #1999.

## 2. The project's revisions

*Project properties* has a page **Revisions**: the project's revision history,
the latest last.

| Column | Meaning |
|---|---|
| Revision | the revision name or number |
| Date | typed as you like; a new row gets today's date, ISO 8601 |
| Description | what changed |
| Author | who made it |
| Approved by | who approved it |

![The Revisions page of Project properties: the buttons Add a revision and Remove above a table with columns Revision, Date, Description, Author and Approved by, holding revisions A, B and C](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/revisions-project-properties.png)

The buttons **Add a revision** and **Remove** are above the table.

- **Add a revision** adds a row dated today and starts editing it.
- **Remove** deletes the selected row.
- Return in the table ends the edit of a cell and does not close the dialog.
- Saved in the `.qet` as `<revisions><revision .../></revisions>`, empty fields
  left out. A `.qetdb` keeps it in `project_setting`; no new table.
- A public view, `qet_revisions`, has one row per revision in order:
  `position` (from 1), `revision`, `date`, `description`, `author`, `approver`.
  See [Project database](project_database).

Added in #1998.

## 3. The revision table on a folio

**Lists → Add a revision table** prints the revision list on a folio. It opens
the usual table dialog (font, alignment, margins, adjust to the folio,
continue on new folios).

![A revision table on a folio: the three revisions of the project in columns Revision, Date, Description, Author and Approved by](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/revisions-table-on-folio.png)

- The columns are **Revision, Date, Description, Author, Approved by**, one row
  per revision, latest last.
- The table follows the list: change **Project properties → Revisions** and the
  table updates.
- Dates show as the other database tables show them, in the system's short
  format. The Revisions page keeps them as typed.
- It is saved like the other database tables, so it opens, prints and exports
  like a parts list.

Added in #2000.

## 4. The project's drawing standard

*Project properties → General* has **Drawing standard:**

| Choice | Meaning |
|---|---|
| As before | default; nothing is stored |
| IEC | the project is drawn to IEC |
| NFPA | the project is drawn to NFPA |

It changes nothing by itself: features to come will follow it. It is stored as
the project property `drawing_standard` (`iec`, `nfpa`) inside `<properties>`,
where an older QElectroTech keeps it when it saves the project. A value this
QElectroTech does not know is kept as typed and treated as As before; the list
shows it and keeps it unless you choose another.

### Saving over a newer project

When a project was saved by a newer QElectroTech and you press save in an older
one, a message **Save over a newer project?** says saving may lose what the
newer version added. It is asked once per session. **Cancel** and use *File →
Save as* to keep the newer file as it is.

Added in #2005.

## See also

[Designations and structure boxes](designations_and_structure_boxes) ·
[Plants and locations](plants_and_locations) · [Title block templates](title_blocks) ·
[Project database](project_database) · [Variables & formulas](variables)

> Checked against build `b49ce16c4` on 2026-11-27 (by hand: the screenshots and menu paths in the sections added on 2026-11-27 were taken on that build; the other details of those sections read from source).

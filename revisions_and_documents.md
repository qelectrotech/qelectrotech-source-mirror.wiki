# Revisions, document kinds and drawing standard

Four project-level settings that describe the documents rather than the
drawing: what kind of document each folio is, the project's revision history
(which sheets each revision changed, who made it, and a lock once it is
closed), the standard the project is drawn to, and the ISO 7200 document
fields (owner, document number, type, status, approver). None of them changes an existing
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
| Sheets | the sheets the revision changed (§4) |
| Status | *open* or *closed* when the revision was started with **Start a revision**; empty for a revision typed in (§5) |

![The Revisions page of Project properties: the buttons Add a revision and Remove above a table with columns Revision, Date, Description, Author and Approved by, holding revisions A, B and C](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/revisions-project-properties.png)

The buttons are above the table: **Add a revision**, **Remove** and **Sheets...** (§4),
then **Start a revision**, **Close the revision** and **Reopen** (§5 and §6).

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

## 4. The sheets each revision changed

A revision can say which sheets it changed, as older drawing sets do in their
sheet list: one column per revision, an X on each sheet it changed.

| Where | What |
|---|---|
| **Project properties → Revisions**, column **Sheets** | the sheets ticked, by position (`2, 5, 7`). Double-click the cell, or select the row and press **Sheets...**, to tick them in a list headed *Sheets changed by revision A* |
| **Sheet properties**, box **Revisions that changed this sheet** | the same ticks from the sheet's side: one line per revision. Shown only when the project has revisions |
| **Lists → Add a summary**, column **Revisions** | one column per revision, headed by its index (`A`, `B`…), oldest first, with an X on the sheets it changed. A revision added is a column added; nothing to edit |
| **Lists → Add a revision table**, **Only this sheet's revisions** | the table lists only the revisions that changed the sheet it is on: a revision box for each sheet |

- Ticking from either side changes the same list.
- A sheet removed from the project stays in the list but is no longer shown.
- Saved as one attribute of the revision, `folios="{uuid} {uuid}"`, written
  only when set. `qet_revisions` gains a `folios` column, the sheets' uuids
  separated by a space.

## 5. An open revision ticks the sheets edited

Ticking by hand is easy to forget after days of work on many sheets. A
revision can instead be **open**: every sheet edited while it is open is
ticked on it.

![The Revisions page with revision A open: its Sheets column shows 4, the sheet edited since it was started; Start a revision is greyed out and Close the revision is available](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/revisions-open-sheets.png)

| Button | Does |
|---|---|
| **Start a revision** | adds a revision dated today, with the next index (`B` after `A`, `04` after `03`; empty after `Z` or a name), and opens it. Greyed out while one is open |
| **Close the revision** | finishes the open revision (§6) |
| **Reopen** | opens the selected closed revision again |

![The Revisions page: revision A closed with its description Lamps moved and sheets 2, 3, and revision B just started below it, open, with its Sheets column still empty](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/revisions-start-next.png)

The **Status** column says *open* or *closed*; a revision typed in with **Add a
revision** has none.

- **Start a revision** gives the new row today's date and the user's name as its
  author (§7). The index follows the last row's: a number keeps its width
  (`09` gives `10`, `003` gives `004`), a single letter gives the next letter in
  its case. After `Z`, after a longer name, or after a row with no index it is left
  empty to type.
- **Close the revision** asks for the details (§6).
- **Reopen** works on the selected closed revision, and only while none is open.
- All three are greyed out when the project file is read-only. A project that is
  only locked by a closed revision is not read-only: that is where you unlock it.

- A sheet is ticked when an edit is made on it, and when an edit made elsewhere
  (search and replace, a script, a terminal strip) changes its items.
- A table, a cross-reference or a folio report changing because of an edit on
  another sheet does not tick its own sheet.
- Undoing an edit keeps the tick. Opening the project, or a drag cancelled
  with Escape, ticks nothing.
- Saved as `state="open"` or `state="closed"` on the revision. A revision
  without a state, typed in or from an older project, is never ticked.

## 6. Closing a revision locks the project

**Close the revision** asks what the revision was:

![The Close revision A dialog: Description, Date (today) and Approved by, the note that the sheets can no longer be edited, and the buttons Cancel and Close the revision](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/revisions-close-dialog.png)

The date is the day it is closed. Once the last revision is closed and none is
open, the project is **locked**:

- its sheets cannot be edited, as when a project is read-only;
- its title says `[revision A closed]`;
- **Undo** and **Redo**, and the Undo panel, are off until it is unlocked;
- it can still be saved;
- **Project properties → Revisions** still works: **Start a revision**, or
  **Reopen** on a closed one, unlocks it.

![The Revisions page with revision A closed: its description Breaker moved, Sheets 4, Status closed, and Start a revision available again](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/revisions-closed.png)

A revision without a state never locks, so a project from before this works
as it did. Adding a row with **Add a revision** after a closed one unlocks the
project too.

## 7. Who edited it, and the changes on screen

**Settings → Configure QElectroTech → General → Projects → User name** is the
name written on revisions. Left empty, your login name is used (it shows in
the empty field).

- **Start a revision** writes the user as its author.
- Each edit while it is open adds the user editing to its author, once:
  `SR, JD`.

The items edited while a revision is open (symbols, wires, shapes, texts,
pictures) are framed in orange:

![A socket on a sheet framed by a dashed orange rectangle: it was moved while the revision was open](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/revisions-changes-framed.png)

- The frames are drawn on screen only: printing and exporting never show them.
- **Display → Mark the changes of the open revision** turns them off and on (on
  by default).
- They go when the revision is closed, and come back if it is reopened.
- Saved as `items="{uuid} …"` on the revision.

## 8. The project's drawing standard

*Project properties → General* has **Drawing standard:**

| Choice | Meaning |
|---|---|
| As before | default; nothing is stored |
| IEC | the project is drawn to IEC |
| NFPA | the project is drawn to NFPA |

On its own it changes only what the sections below say. It is stored as
the project property `drawing_standard` (`iec`, `nfpa`) inside `<properties>`,
where an older QElectroTech keeps it when it saves the project. A value this
QElectroTech does not know is kept as typed and treated as As before; the list
shows it and keeps it unless you choose another.

### IEC row letters

Under **IEC** the rows of every sheet are lettered without I and O, which read
like 1 and 0 (IEC 61082-1, 5.7.3.4): `A` to `H`, `J` to `N`, `P` to `Z`, then
`AA`. A sheet has eight rows (A to H) by default, so only sheets with nine or
more rows change: the ninth row is `J` instead of `I`.

![Two copies of a twelve-row sheet side by side: on the left, As before, the rows are A to L, I among them; on the right, IEC, the rows are A to H, J, K, L, M](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/revisions-iec-row-letters.png)

- The letters follow the standard everywhere a cell is written: the border and the
  rulers, cross references, `%l` in labels and report texts, the symbol positions
  in the project database and the reports, and *Jump to element*. A row typed
  with an I or an O is no row under IEC.
- A label already written from `%l` keeps its text, as it does when a symbol moves.
- **As before** and **NFPA** keep all 26 letters.
- Choosing or leaving IEC builds no sheet: the database renames the cells of the
  sheets not built yet. The tooltip of the list says: *With IEC the rows of the
  folios are lettered without I and O, which read like 1 and 0. As before keeps the
  project exactly as it always was.*
- Rows past `Z` sort as text in cross reference lists (`AA` before `B`); that holds
  for every standard.

Added in #2100.

### IEC cross references

Choosing **IEC** in the list also sets the cross references and sheet
references to the form of IEC 61082-1 (clause 5.8): `/3.B2`, and `/.B2` when
the target is on the same sheet (see [`%sf` and `%sF`](variables)).

| Field (*Project properties → New sheet*) | As before | IEC |
|---|---|---|
| *Cross-references*, master label, every type | `%f-%l%c` | `/%sf.%l%c` |
| *Cross-references*, slave label, every type | `(%f-%l%c)` | `(/%sf.%l%c)` |
| *Sheet references* label | `%f-%l%c` | `/%sf.%l%c` |

- Only a field still holding the value in the other column changes. A label
  you typed yourself is kept.
- Choosing **As before** or **NFPA** again puts back the As before values
  where a field still holds the IEC one.
- The fields on the *New sheet* page change as soon as IEC is chosen, so you
  can check them before pressing **OK**. Nothing is saved until **OK**.
- Only choosing in the list does this. Opening the dialog of a project that is
  already IEC and pressing **OK** leaves the labels as they are.

The tooltip of the list says so: *Choosing IEC writes cross references and
folio reports as /3.B2, and /.B2 on the same sheet, where they are still as
QElectroTech gives them.*

### IEC wire text side

Choosing **IEC** also puts the text of new wires above a horizontal wire and to
the left of a vertical one (IEC 61082-1, 7.1.3.5), where it is still below and
to the right. The tooltip of the list says so. See
[Where the wire text goes](conductors) for this and for moving the texts of the
wires already drawn.

### Saving over a newer project

When a project was saved by a newer QElectroTech and you press save in an older
one, a message **Save over a newer project?** says saving may lose what the
newer version added. It is asked once per session. **Cancel** and use *File →
Save as* to keep the newer file as it is.

Added in #2005.

## 9. The document fields (ISO 7200)

*Project properties → General* has a group **Document (ISO 7200)** under the
project title, with five boxes:

![the Document (ISO 7200) group of Project properties with five boxes filled in](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/iso7200-project-properties.png)

| Box | Project variable |
|---|---|
| **Legal owner:** | `%{owner}` |
| **Document number:** | `%{code}` |
| **Document type:** | `%{type}` |
| **Document status:** | `%{status}` |
| **Approved by:** | `%{approval}` |

They are ordinary [project variables](variables) with their own boxes: the
shipped **ISO7200_A4_V1** title block already reads these five names, and any
title block of your own can use them in the same way. Nothing in the file
format changes, so an older QElectroTech opens the project and keeps them as
variables. Hovering a box shows the variable it fills.

- **The five no longer appear in the variables table** below the group; the
  boxes are the only place to edit them. A variable of the same name typed in
  the table while the box is empty is still taken.
- **A folio's own value wins.** A value typed in the folio's own properties
  (its additional fields) for the same name shows on that folio; the project's
  value shows on every folio that has none.
- **An empty box stores nothing**, so a project that never used the group
  saves as before. If the project already had the variable, a box you clear
  keeps it empty rather than removing it, so a title block shows nothing there
  instead of the literal `%{owner}`.
- On a read-only project the boxes cannot be edited.

Added in #2204.

## See also

[Designations and structure boxes](designations_and_structure_boxes) ·
[Plants and locations](plants_and_locations) · [Title block templates](title_blocks) ·
[Project database](project_database) · [Variables & formulas](variables) ·
[Project files](project_files) (the IEC-A3 template)

> Checked against build `7e82f9b88` on 2026-12-19 (section 9: by hand on that build, the five boxes filled in on an example project in Project properties → General and the picture taken there; the variable names, the table exclusion, the folio-over-project rule, the empty-box handling and the read-only state read from `projectconfigpages.cpp`, `qetproject.cpp` and `bordertitleblock.cpp`, and the ISO7200_A4_V1 title block checked to read all five names; saving, reopening and a title block rendering them were not run). Earlier: checked against build `98d04e2a9` on 2026-12-14 (upstream master, build-fast of that tree; sections 5 and 8: by hand on a demo project of three sheets, a revision started, edited on two sheets, closed with a description and the next one started, and IEC chosen on a sheet of twelve rows; the index rule, the greyed buttons and the row letters read from source). Earlier: checked against build `1f5c455c0` on 2026-12-08 (section IEC wire text side: by hand on that build, the tooltip and the New sheet defaults after choosing IEC; ctest `tst_wiretextside`). Earlier: checked against build `3a105a86f` on 2026-12-07 (section IEC cross references: ctest `tst_xrefsamefolio::dialogFollowsTheStandardPicked` and `openingTheDialogChangesNothing` on the PR #2105 branch, labels and tooltip read from source). Earlier: checked against build `e5efd62e9` on 2026-12-06 (master `6d5e9385d`, with #2093 to #2096 merged, plus PR #2099; ctest `tst_revisionlock::undoIsOffWhileLocked` and `tst_revisionautomark::aCancelledDragIsNoEdit`, full suite 375/375, for Undo off while locked and the cancelled drag; the not-yet-merged notices taken out). Earlier: checked against build `a06b8c1e9` on 2026-12-06 (sections 4 to 7: by hand on the example project, Start a revision, a symbol dragged on sheet 4 ticked only that sheet and was framed, Close the revision and the lock, on that branch; ctest `tst_revisionfolios`, `tst_revisionautomark`, `tst_revisionlock`, `tst_revisionusermarks` for the rest, with the Sheets list, the summary column, the table option and Sheet properties read from source). Earlier: checked against build `b49ce16c4` on 2026-11-27 (by hand: the screenshots and menu paths in the sections added on 2026-11-27 were taken on that build; the other details of those sections read from source).

# Folio groups

A big project is easier to find your way in when its folios are sorted into
parts: "Packing line", then "Cabinet CP1", then "Power". QElectroTech calls
the first level a **folio group** and the second a **sub-group**. They are
two ordinary fields of a folio (they cost nothing and change nothing in the
drawing), and four things use them:

| You want | Where | § |
|---|---|---|
| A tree of folios in the Projects panel | the setting *List folios by group and sub-group in the Projects panel* | [3](#3-the-projects-panel-as-a-tree) |
| To change a field on every folio of a group at once | right-click a group row, **Group properties...** | [4](#4-group-properties) |
| To print or export one group | *Check one group...* in **Print** and **Export in pdf**; `--folio-group` on the command line | [5](#5-printing-or-exporting-one-group) |
| A summary that reads as a contents page | **A heading row before each folio group and sub-group** | [6](#6-headings-in-the-summary) |

Nothing here changes a project until you type a group. A project that uses
none saves as before, and an older QElectroTech opens a project with groups
without complaint (it skips the two fields).

---

## 1. What a group and a sub-group are

Type them in the folio's properties (**Edit → Sheet properties**, Ctrl+L) in **Folio group:** and **Folio sub-group:**. The box
tips read "The group this folio belongs to. Left empty, it is the plant." and
"The sub-group of this folio within its group. Left empty, it is the
location."

**Left empty, the group is the folio's plant (=) and the sub-group its
location (+).** So a project already organised by plant and location needs
nothing typed: it has its groups already. Typing a group on a folio replaces
the plant for this purpose only; the plant itself, and the designations built
from it (see [Designations and structure boxes](designations_and_structure_boxes)),
are not touched.

A folio with neither a group nor a plant has **no group**. It is not listed
under any group row and is not offered for printing by group; it is still in
the project, in the same place, and *All folios* picks it.

The two values are also available elsewhere:

| Where | What |
|---|---|
| Title blocks | the variables `%{folio_group}` and `%{folio_subgroup}`; they give the value shown above, so the plant or location when the field is empty |
| Summary table | **Folio group** and **Folio sub-group** are offered as columns (they are not added to a summary you already have) |
| `qet_folios` view of the [project database](project_database) | the columns `folio_group` and `folio_subgroup` |
| Folio properties | the two fields are saved in the project only when typed |

### A new folio takes the group of the one before it

*Settings → Configure QElectroTech → General → Projects*, group **Folios and
macros**, has **A new folio takes the group and sub-group of the folio before
it**, off by default.

- Only a group typed on the folio before is taken. A folio whose group is just
  its plant leaves the new folio with its own plant. The first folio has none
  before it.
- Undo and redo carry the two values.

---

## 2. Levels: `PlantA / LocX`

A name can have levels. Write them with a **slash with a space on each
side**:

```text
PlantA / LocX
```

That is two levels, `PlantA`, then `LocX` inside it. Every place that sorts
folios by group (the Projects panel, printing, the command line, the summary
headings) reads the name that way.

| Rule | Example |
|---|---|
| The separator is a slash **with spaces on both sides** | `Packing line / Cabinet CP1` is two levels |
| A slash without spaces is part of the name | `I/O lists` is one level |
| Extra spaces round the slash and a level are ignored | `PlantA  /  LocX` is `PlantA`, `LocX` |
| A group's levels are above its sub-group's | group `Packing line / Cabinet CP1`, sub-group `Power / Contactors` is four levels, the first two from the group and the last two from the sub-group |

Levels work the same in the group and in the sub-group, so a project that
uses the plant and the location for the groups can put the plant's own levels
in them too.

---

## 3. The Projects panel as a tree

Tick *Settings → Configure QElectroTech → General → Projects*, group **Folios
and macros**, **List folios by group and sub-group in the Projects panel**
(off by default). The panel then nests the folios under rows for their group
levels, then their sub-group levels.

![The Projects panel with folios listed by group: rows for Packing line, Cabinet CP1 and Cabinet CP2, then Power and Gates under Cabinet CP1, with the folios below](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/folio-groups-panel-tree.png)

- A level is shown **only where it splits the folios**. If all the folios of a
  project have the same group, there is no group row; if all folios of a group
  have one sub-group, that row is left out too. A project with no groups, or
  with one place, stays a flat list.
- A folio whose group or sub-group is empty sits directly under the row
  above it.
- **The folio order does not change.** Group rows come in the order of their
  first folio. So **Move this sheet up** and the other move commands still
  change the folio numbers, but a row may seem not to move when the folio
  beside it is in another group.
- Changing a folio's group moves it in the tree at once. Rows you folded stay
  folded, and the selection is kept.
- Pointing at a row shows *Folio group: name* or *Folio sub-group: name*.
- The group rows open when a project opens.

A folio's right-click menu is the same as in a flat list (see
[The Projects panel](projects_panel)).

---

## 4. Group properties

Right-click a **group or sub-group row** in the Projects panel and choose
**Group properties...**. It sets the same fields as the folio properties, on
**every folio under that row** in one step. The command is greyed out in a
read-only project.

![The Group properties dialog for Cabinet CP1: seven fields, the two last holding the folio group and sub-group, and the box Also change the folios that have their own value](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/folio-groups-properties.png)

The dialog says *Group Cabinet CP1: 6 folio(s). A value set here is given to
every folio of the group that has the group's value.* and has seven fields:

| Field | Same as in the folio properties |
|---|---|
| **Higher-level function (==):** | the `==` part of the designation |
| **Plant:** | the plant (`=`) |
| **Higher-level location (++):** | the `++` part |
| **Location:** | the location (`+`) |
| **Document kind (&&):** | the IEC 61355 document kind |
| **Folio group:** | the folio group |
| **Folio sub-group:** | the folio sub-group |

- **The group's value of a field is the one most of its folios have.** The
  box shows it. A folio that has another value was given it by hand; a note
  beside the box says how many (*2 folio(s) with their own value*).
- **Only the fields you edit change.** A field you leave as it was is not
  touched.
- **Folios with their own value keep it**, unless you tick **Also change the
  folios that have their own value**. The box is greyed out when no folio has
  its own value.
- The whole change is **one undo step**.

---

## 5. Printing or exporting one group

### In the Print and Export to PDF window

When the project has groups, the window of **File → Print** and **File →
Export in pdf** has a list under **Uncheck all**. Its first entry reads
**Check one group...**; the others are the project's groups, each followed by
its sub-groups, each level set in under the one above it, with the number of
folios it picks: `Cabinet CP1 (6 folio(s))`. Pointing at an entry shows its
full name (`Packing line / Cabinet CP1`).

![The print window: the sheet list with Check all and Uncheck all, and under them the list Check one group... opened on the groups of the project](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/folio-groups-print-list.png)

Choosing an entry **checks its folios and unchecks all the others**. The
list then returns to **Check one group...**. Tick or untick single sheets
afterwards as usual; the group list only sets the ticks.

- Choosing a group picks the folios of its levels below it too: *Packing line*
  picks the folios of *Packing line / Cabinet CP1* and *Cabinet CP2*.
- A level that holds exactly the folios of the level above it picks nothing
  more, so it is not listed.
- Folios with no group are not offered; **Check all** picks them.
- The list is not there when the project has no groups and no plants.

### On the command line

`--folio-group` and `--folio-subgroup` export only the folios of one group.
They work with `--export-pdf`, `--export-png`, `--export-svg` and
`--export-dxf`:

```bash
# the folios of the group "Packing line / Cabinet CP1", as one PDF
qelectrotech --export-pdf --folio-group "Packing line / Cabinet CP1" project.qet cp1.pdf

# only the sub-group "Power" of that group, one PNG per folio
qelectrotech --export-png --folio-group "Packing line / Cabinet CP1" \
             --folio-subgroup "Power" project.qet out_dir
```

| Flag | Does |
|---|---|
| `--folio-group G` | exports the folios whose group is `G`, or has `G` as its first levels (`"Packing line"` picks `"Packing line / Cabinet CP1"` too) |
| `--folio-subgroup S` | with `--folio-group`, narrows it to the sub-group `S` (or a sub-group starting with the levels of `S`). The group must then be given in full |

- **Image files keep the folio's number in the project**, not its number
  within the group. A folio's file has the same name whether you export all
  folios or one group.
- A name that matches no folio **exits with code 2** and lists the groups the
  project has, each with its flags, so you can copy one:

  ```text
  No folio in group 'Plant'. Its groups are:
    --folio-group "General"  (3 folio(s))
    --folio-group "Packing line"  (27 folio(s))
    --folio-group "Packing line / Cabinet CP1"  (12 folio(s))
    --folio-group "Packing line / Cabinet CP1" --folio-subgroup "Power"  (4 folio(s))
    --folio-group "Packing line / Cabinet CP1" --folio-subgroup "Gates"  (8 folio(s))
    --folio-group "Packing line / Cabinet CP2"  (15 folio(s))
    --folio-group "Utilities"  (20 folio(s))
  ```
- `--folio-subgroup` without `--folio-group`, a flag without a name, a flag
  given twice, or `--folio-group` on another export (a CSV list for example)
  also exits with 2.
- The group a folio belongs to is the one its title block shows: its own, else
  its plant and location.

The other exports are in [CLI reference](cli_reference); the print window in
[Printing and exporting](printing_and_export).

---

## 6. Headings in the summary

A summary table on a folio (**Lists → Add a summary**) can read as a
contents page. In its query dialog, tick **A heading row before each folio
group and sub-group**. The table then has a row of its own with the name of
each group, then of each sub-group, above its folios.

![A summary table: a heading row Packing line, a row Cabinet CP1 set in under it, a row Power, and the folios of that sub-group below](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/folio-groups-summary.png)

- **The names of levels are set in**, four spaces for each level below the
  first. `PlantA / LocX` gives a row `PlantA` and, set in under it, a row
  `LocX`. A heading comes only for a level that **changed** from the row
  before.
- The sub-group rows are set in one level further than the group's last
  level. Folios with no group come under a row **No group**.
- **A heading is written for every group and sub-group the folios have**, also where the Projects panel shows no row for it because all the folios of the group share one sub-group. A folio with no sub-group of its own shows its location, so the first rows of the picture above (*General*, then *-IGC*) are a group and the location its folios fall back to.
- The heading is written in the **first column** of the summary.
- The box is saved with the table (`group_headings="true"`, only when on) and
  is off by default. An older QElectroTech shows the table without headings.
- It works for a summary whose query reads the folio list alone. A query
  written by hand that joins other views, uses a sub-query or a union gets no
  headings, and the box does nothing for it (its tip says so).

---

## 7. Limits

- The image **File → Export** dialog (PNG, JPEG, BMP, SVG, DXF) has **no
  group list**. To export one group as images, use the command line.
- **Group properties** edits the fields of the folio properties. It does not
  change the folio titles, numbers or drawings.
- A folio with no group and no plant is outside every group (see §1).

---

## See also

[Designations and structure boxes](designations_and_structure_boxes) ·
[Plants and locations](plants_and_locations) ·
[The Projects panel](projects_panel) ·
[Printing and exporting](printing_and_export) ·
[Reports and lists](reports_and_lists) ·
[Building a custom nomenclature or summary table](nomenclature_query) ·
[CLI reference](cli_reference) · [Project database](project_database)

Added in #1808, #1811, #1816, #1965 (groups, panel tree), #2184 (print and
export one group), #2186 (Group properties), #2187 (summary headings), #2188
(levels).

> Checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand on a 15-folio copy of `examples/industrial.qet` with groups typed in the XML (`Packing line / Cabinet CP1` and so on): the Projects panel tree with the setting on, **Group properties...** from the right-click menu on a group row (dialog opened, cancelled, not applied), the **Check one group...** list in *Export in pdf* (a group chosen, sheets ticked and unticked), **Lists → Add a summary** with the heading box ticked (headings seen on the saved folio), and on the command line `--folio-group` with and without `--folio-subgroup` (4 folios exported), an unknown group (exit 2 with the list), `--folio-subgroup` alone (exit 2) and `--folio-group` on `--export-bom` (exit 2). Read from source only: the group matching rules, the undo step of Group properties, the heading text rules, the settings labels. Not run: printing to a printer, `--export-pdf`/`--export-svg`/`--export-dxf` with `--folio-group`, applying Group properties.

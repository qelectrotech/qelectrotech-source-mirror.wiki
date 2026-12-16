# The Projects panel, and working with several projects

The **Projects** panel, on the left of the window, lists every open project
with its sheets, and the title-block templates you can use. Most of what you
do to a sheet as a whole (add it, move it, copy it, delete it) is done from
here, by right-click or by a function key. This page covers the panel, the
buttons above the sheet tabs, and the commands for working with several
projects at once.

| Topic | § |
|---|---|
| What the panel lists | [1](#1-what-the-panel-lists) |
| How sheets are named and grouped | [2](#2-how-sheets-are-named-and-grouped) |
| Right-click menus | [3](#3-right-click-menus) |
| Moving sheets with the function keys | [4](#4-moving-sheets-with-the-function-keys) |
| Several projects: tabs or windows | [5](#5-several-projects-tabs-or-windows) |
| The buttons beside the sheet tabs | [6](#6-the-buttons-beside-the-sheet-tabs) |

---

## 1. What the panel lists

| Entry | What it is |
|---|---|
| **QET title blocks**, **Company title-blocks**, **User title blocks** | the title-block templates that come with QElectroTech, your company's and your own. The folders are set in *Settings → Configure QElectroTech → General → Collections* ([Preferences](preferences#collections)) |
| **Project « title : path »** | each open project. A `*` at the end of the window title means unsaved changes |
| the sheets of a project, in order | one line per sheet |
| **Embedded title blocks** | the templates the project carries inside itself |

The **Filter** box at the top narrows the list to what you type.

**Double-click** opens:

| On | Opens |
|---|---|
| a project | its *Project properties* |
| a sheet | its *Sheet properties* |
| a title-block template | the title-block template editor ([Title block templates](title_blocks#8-the-template-editor)) |

A single click on a sheet shows it.

---

## 2. How sheets are named and grouped

Each sheet line reads `<number> - <title>`. Which number depends on
*Use sheet numbers instead of their position in the project* (**General →
Projects**, on by default):

| Setting | The number shown | Example |
|---|---|---|
| on | the sheet's own number, the one its title block shows (its folio field) | `2/4 - ARRIVEE PUISSANCE` in a project whose title blocks number sheets as `%id/%total` |
| off | its place in the project, counting from 1 | `2 - ARRIVEE PUISSANCE` |

The same choice applies to the sheet names in the results of
[Search and replace](search_and_replace) and to the sheet part of the plain
`folio-cell` cross references.

Two more settings in the **Folios and macros** group of the same tab:

| Setting | Default | Effect |
|---|---|---|
| *List folios by group and sub-group in the Projects panel* | off | the sheets are nested under their group and sub-group; a sheet with no group of its own is listed under its plant and location. A level is shown only where it splits the sheets, so a project without groups stays a flat list |
| *A new folio takes the group and sub-group of the folio before it* | off | a sheet added after one that has a group typed on it takes that group and sub-group |

![The Projects panel with the sheets nested under group and sub-group rows](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/folio-groups-panel-tree.png)

A group or sub-group name can have **levels**, written with a slash and a
space on each side: `Packing line / Cabinet CP1` gives a row *Packing line*
with a row *Cabinet CP1* inside it. A level is a row only where it splits the
sheets. The sheet order is not changed by the grouping; group rows come in the
order of their first sheet.

**Right-click a group or sub-group row** for one command, **Group
properties...**: it sets the plant, location, document kind, group and
sub-group of every sheet under the row in one step (one undo). Sheets that
have their own value for a field keep it unless the box *Also change the
folios that have their own value* is ticked.

Both are described on [Folio groups](folio_groups); the fields themselves on
[Designations and structure boxes](designations_and_structure_boxes).

---

## 3. Right-click menus

What the menu offers depends on the line you right-click.

**On a project**

| Command | What it does |
|---|---|
| **Activate this project** | brings its tab (or window) to the front |
| **Project properties** | the project's title, defaults and numbering |
| **Add a sheet** | a new empty sheet at the end of the project |
| **Close this project** | closes it, asking first if it has unsaved changes |

**On a sheet**

![The right-click menu of a sheet in the Projects panel](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/projects_panel-sheet-menu.png)

| Command | Key | What it does |
|---|---|---|
| **Sheet properties** | | the sheet's title block, border and wire defaults |
| **Insert a sheet number above** | | a new empty sheet just before this one |
| **Insert a sheet number below** | | a new empty sheet just after this one |
| **Delete this sheet** | Del | asks *Are you sure you want to delete this sheet from the project?* first |
| **Copy and paste** | | adds a copy of the sheet at the end of the project: its title block, border and everything drawn on it |
| **Move this sheet to the beginning** | F5 | makes it the first sheet |
| **Move this sheet up × 10**, **× 100** | F8, F9 | ten or a hundred places towards the start |
| **Move this sheet up** | F3 | one place towards the start |
| **Move down this sheet** | F4 | one place towards the end |
| **Move down this sheet × 10**, **× 100** | F6, F7 | ten or a hundred places towards the end |

Several sheets can be selected (Ctrl+click, Shift+click) and deleted, copied
or moved together. Every command except **Sheet properties** is greyed out in
a read-only project.

**On a group or sub-group row** (with *List folios by group and sub-group in
the Projects panel* on)

| Command | What it does |
|---|---|
| **Group properties...** | opens a dialog to set the plant, location, document kind, folio group and sub-group of all the sheets under the row. Greyed out in a read-only project |

**On a title-block template**

| Command | What it does |
|---|---|
| **New template** | opens the template editor on a new, empty template (on a collection or on *Embedded title blocks*) |
| **Edit this template** | opens it in the template editor |
| **Delete this template** | removes it |

**On anything that is a file or a folder** (a template collection, a template
file), two more commands come first:

| Command | What it does |
|---|---|
| **Open the underlying directory** | opens the folder in your file manager. For a file, the folder it is in |
| **Copy full path to clipboard** | the full path of the file, with your system's separators |

---

## 4. Moving sheets with the function keys

The function keys of §3 work while the Projects panel has the focus (click a
sheet first). A move that would go past the start or the end is greyed out
instead of stopping halfway: **up × 10** needs at least ten sheets above the
selection, **down × 100** a hundred below it, and so on. In a four-sheet
project only the one-place moves and **to the beginning** are available.

The keys can be changed in *Settings → Customize... → Shortcuts*, category
**Elements panel** (the panel's name in the source) — see
[Customising QElectroTech](customising).

Sheets cannot be dragged in the panel: move them with these commands. A
title-block template, on the other hand, can be dragged from the panel onto a
sheet, which then uses it.

---

## 5. Several projects: tabs or windows

Open projects are shown as **tabs** across the top of the drawing (the
default) or as **windows** inside the main window. Switch with **Display →
Display projects → using tabs / using windows**, which applies at once; the
start-up choice is *Use tabs* / *Use Windows* in **General → Appearance**.

The **Windows** menu:

| Command | Key | What it does |
|---|---|---|
| **Close** | | closes the current project |
| **Tile**, **Cascade** | | arrange the project windows side by side or stacked. Greyed out in tabs mode |
| **Next project** | Ctrl+Tab | shows the next open project. Greyed out with only one project open |
| **Previous project** | Ctrl+Shift+Tab (listed as *Ctrl+Shift+Backtab*) | shows the previous one |
| one line per open project | | shows that project; the current one is marked |

Next and previous project are the project tabs (or windows); moving between
the *sheets* of one project is §6.

---

## 6. The buttons beside the sheet tabs

| Button | What it does |
|---|---|
| **Go back to the start of the project** | shows the first sheet |
| **go one page left** | the sheet before |
| **go one page right** | the sheet after |
| **Go to the end of the project** | the last sheet |
| **Add a sheet** (at the right end) | a new sheet at the end of the project |

[Finding your place on a sheet](navigating_folios) covers moving inside one
sheet, and [Keyboard-only control](keyboard_control) working without a mouse.

---

## See also

* [Preferences reference](preferences) — the settings named on this page
* [Folio groups](folio_groups) — levels, Group properties, printing a group
* [Designations and structure boxes](designations_and_structure_boxes) — the plant and location fields
* [Title block templates](title_blocks) — the templates listed in the panel
* [Keyboard-only control](keyboard_control)
* [User manual](user_manual)

> Checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand: the group tree with levels and **Group properties...** on the right-click menu of a group row (dialog opened); the rule that a level shows only where it splits the sheets seen on a 15-sheet project; the dialog fields read from `foliogroupdialog.cpp`.
> Earlier: checked against build `7d5728e20` on 2026-12-05 (by hand: the sheet right-click menu, F8 on a 50-sheet project, the Windows menu with two projects open in tabs mode; the project and template menus, double-click and the tab buttons read from source).

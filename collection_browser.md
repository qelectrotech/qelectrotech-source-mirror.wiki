# Managing collections

This page covers the **Elements panel** itself — organizing folders, moving
and deleting elements, and what "writable" actually means day to day.
Separate pages cover the file format (**[Elements XML](elements_XML)**) and
drawing one element (**[Using the element editor](element_editor)**).

Source: `sources/ElementsCollection/` — `elementscollectionwidget.cpp` (the
panel), `elementstreeview.cpp` / `elementscollectionmodel.cpp` (the tree),
`elementslocation.cpp` (identity and writability).

---

## 1. Two tabs, one panel

The Elements panel has two tabs:

| Tab | Shows |
|---|---|
| **Collections** | the element tree — common, custom, company, and anything embedded in the current project |
| **Templates** | reusable diagram fragments ("macros") you can drop onto a folio, separate from single elements |

A macro is a saved chunk of diagram content — elements, conductors, whatever
was selected — dropped back in as a group at a click. It is a distinct
mechanism from an element and isn't covered further here; the browsing and
folder-management rules on this page apply equally to both tabs.

The **search box** at the top filters the current tab as you type.

---

## 2. The three collections, and which ones you can actually edit

| Collection | Location | Writable? |
|---|---|---|
| **Common** | ships with QET | **No — always read-only**, regardless of file permissions on disk |
| **Custom** | yours | yes |
| **Company** | shared within an organisation | yes |
| **Embedded** | inside the open project | follows the project — read-only if the project itself is read-only |

The common collection's read-only status is **not a permissions check** —
`ElementsLocation::isWritable()` refuses it unconditionally, by path. That's
why New folder, New element, rename and delete are always greyed out there,
even running as an administrator.

All three top-level paths (plus the two title-block-template paths and the
macros path) can be relocated from **[Preferences → General](preferences)**.

---

## 3. Organizing elements

Right-click in the tree for:

| Action | Does |
|---|---|
| **New folder** | creates a sub-folder — only where the collection is writable |
| **New element** | starts the **[new-element wizard](element_editor)** in that folder |
| **Edit the element** | opens it in the element editor |
| **Edit the folder** | rename it |
| **Delete the element** | asks for confirmation, then removes the file — **not undoable** |
| **Delete the folder** | asks for confirmation, then removes the folder and everything in it — **not undoable** |
| **Open the corresponding folder** | reveals the location in your OS file manager |
| **Reload collections** | re-reads the collection tree from disk — useful after editing files outside QET |
| **Show only this folder / Show all folders** | a "solo" filter, to focus the tree on one branch |
| **Folder properties** | filesystem path, plus a count of elements and sub-folders it holds |

**Drag and drop moves elements and folders** between locations in the tree,
subject to the same writability rule — you can drag *out of* the common
collection (copying, since you can't remove the source) but not rearrange
*within* it.

Deletion is real deletion, not a QET-level undo/trash. If a folder or
element might still be needed, move it rather than delete it.

---

## 4. Elements embedded in a project

A project can carry its own copy of elements it uses, independent of any
collection on disk — that's the **Embedded** row above. This is what makes a
`.qet` file self-contained: send someone the file, and elements you pulled
from your custom collection travel with it, correctly rendered, even though
the recipient has no such collection.

---

See also: **[Elements XML](elements_XML)** ·
**[Using the element editor](element_editor)** ·
**[Preferences reference](preferences)** ·
**[Importing EPLAN parts (.edz)](edz_import)**

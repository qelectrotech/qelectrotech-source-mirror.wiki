# Project files: `.qetz` and `.qet`

QElectroTech saves a project in one of two kinds of file:

| | `.qetz` — zipped project | `.qet` — project |
|---|---|---|
| What it is | a zip archive: one file per folio, the symbols, title blocks and pictures as files, and the engineering data in an SQLite database | one XML file holding everything |
| Default for saving | **yes**, since [PR #1472](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1472) (merged 14 October 2026) | it was, before that |
| Opens in | QElectroTech 0.200.1 development builds since 14 October 2026 | every version |
| Size | small: compressed, each picture stored once as an image file | large: pictures are stored as base64 text |

Both hold the same project. Opening a `.qetz` and saving it as `.qet` gives
the same file a plain `.qet` save gives, and older `.qet` files keep opening
as they always did.

The format was added as a choice in
[PR #1462](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1462)
and made the default in #1472; the discussion behind it is
[#1440](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/1440).

---

## 1. What Save does now

| You… | QElectroTech… |
|---|---|
| save a **new project** | asks for a name in **Save as**, with the file type **Zipped project QElectroTech (*.qetz)** selected, unless you chose another start (below) |
| save a project **opened from a `.qetz`** | writes the `.qetz` again |
| save a project **opened from a `.qet`** | writes `name.qetz` **beside** `name.qet` and leaves the `.qet` as it was. The project is then the `.qetz` |
| choose **File → Save as** | lets you pick either file type |
| choose **File → Save a copy for an older QElectroTech** | writes a `.qet` copy; the project keeps its own file |

![The File menu: Save, Save as, then Save a copy for an older QElectroTech, above Close](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/project-files-file-menu.png)

The first time you save a project opened from a `.qet`, a message titled
**Save as a zipped project** says what is happening:

> This project was opened from name.qet. It is saved as name.qetz, beside
> it, in the zipped project format; name.qet stays as it is.
>
> To write a file for a version of QElectroTech that cannot open name.qetz,
> use File > Save a copy for an older QElectroTech.

![The Save as a zipped project message after saving grafcet.qet: it is saved as grafcet.qetz beside it, grafcet.qet stays as it is](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/project-files-save-message.png)

If `name.qetz` already exists there, the same message asks **Replace it?**
first; **Cancel** saves nothing.

The automatic backup (*Automatic backup of projects* in **Settings →
Configure QElectroTech → General**) saves the same way, without the message:
a project opened from a `.qet` gets its `.qetz` beside it.

### The file type Save As starts on

*Save as* always offers **Zipped project QElectroTech (\*.qetz)** and
**Project QElectroTech (\*.qet)**, and **Project QElectroTech, one database
file (\*.qetdb)** while that format is switched on. For a new project, the one
that is selected when the dialog opens (and the suffix of the name it proposes,
`untitled.qetz`) can be changed in **Settings → Configure QElectroTech →
General → Projects**, with **File type Save As starts on for a new project**:

| Choice | Save As starts on |
|---|---|
| **Zipped project (.qetz)** (the default) | `.qetz` |
| **Project (.qet)** | `.qet`, the single XML file |
| **One database file (.qetdb)** | `.qetdb`. Only while **Offer saving a project as one database file, .qetdb (experimental)** is ticked; otherwise the entry is greyed out. If you had chosen it and untick the box, the choice is kept but Save As starts on `.qetz` until the box is ticked again |

It only decides where the dialog starts: you can pick another file type in
the dialog each time. It applies to a project that has no file yet. A project
that was opened from a file starts on `.qetz`, as in the table above.

![The Projects tab of the General settings with the box Offer saving a project as one database file ticked and the list File type Save As starts on for a new project open, showing One database file (.qetdb), Zipped project (.qetz) selected, and Project (.qet)](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/preferences-save-as-start-format.png)

### A read-only folder

If the `.qetz` cannot be written beside the `.qet` — the folder is read-only,
for example — the save fails with *Cannot save* and the file name, and the
project stays the `.qet` it was opened from. Use **Save as** to save it
somewhere else. Development builds from 14 October 2026, before
[PR #1483](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1483),
showed only "Permission denied" and then named a `.qetz` that did not exist.

---

## 2. Keeping `.qet`

There is no setting that makes `.qet` the default again. Two ways to get a
`.qet`:

- **File → Save as**, file type **Project QElectroTech (*.qet)**. The project
  is then that `.qet`, and later saves write it.
- **File → Save a copy for an older QElectroTech**. It writes a `.qet` and
  leaves the project on its own file, so later saves still write the
  `.qetz`. Use it to hand a project to someone on QElectroTech 0.200.0 or
  older.

Typing a name ending in `.qetz` in **Save as** saves a `.qetz` whichever file
type is selected.

---

## 3. Opening

**File → Open** lists both under **QElectroTech project (*.qet *.qetz)**, and
a `.qetz` opens like any project: from the command line, the recent files
list, or a double-click once file types are registered (§7).

**A `.qetz` from a later version.** The file says which format it is and the
oldest format allowed to read it. If a later QElectroTech wrote it but allows
this one to read it, the project opens **read-only**, with the message *This
project was saved by a later version of QElectroTech. It is opened
read-only, so that saving it cannot lose what this version does not know.
Use Save As to keep a copy in this version's format.* If it does not allow
it, the file is refused with a message saying it was made by a later
QElectroTech.

**A damaged or hand-edited `.qetz`** is refused with a message saying what is
wrong: an unsafe or repeated name in the zip, a database whose rows do not
match the folio files, and so on. Nothing in the file is run.

---

## 4. What is inside

A `.qetz` is an ordinary zip; any unzip tool opens it.

```bash
unzip -l project.qetz
```

| Entry | Holds |
|---|---|
| `mimetype` | `application/x-qet-project+zip` |
| `manifest.xml` | the format number, the oldest format allowed to read the file, and the QElectroTech that wrote it |
| `project.xml` | the project's own settings (defaults for new folios, numbering, cables) and the list of its folios, symbols and title blocks, each pointing to its file |
| `project.sqlite` | the engineering data, see below |
| `folios/<uuid>.xml` | one file per folio: what is drawn on it and where |
| `elements/…` | the project's copy of each symbol it uses, as `.elmt` files |
| `titleblocks/<name>.titleblock` | the project's title block templates |
| `images/<sha256>.png` | each picture once, as an image file |

**Each fact is kept once.** The database holds *what things are*; the folio
files hold *where they are drawn*:

| | in `project.sqlite` | in the folio file |
|---|---|---|
| Symbol | its information (label, comment, manufacturer…), label prefix, cross-reference links | which symbol it is, position, rotation |
| Wire | its two ends, number, function, voltage, colour, section | its path, where its number is drawn |
| Folio | title block fields and custom variables | everything drawn on it |
| Terminal strip | its terminals, their order and bridges | the strip as drawn |

What QElectroTech works out again when it opens a folio — a symbol text that
only shows the symbol's information, a wire's description of its ends — is
not stored at all.

**Saving twice gives the same bytes.** Every entry is dated 1 January 1980,
not with the save time, so a project saved again without changes is
byte-for-byte the same file
([PR #1467](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1467)).
Development builds from before that wrote dates that unzip tools showed as
1979 or 1901.

The full format — every table and column, how rows are keyed, the version
rules and what reading checks — is `sources/container/QETZ-FORMAT.md` in the
source tree.

### The tables in `project.sqlite`

| Table | One row per |
|---|---|
| `meta` | setting of the file, including `format` |
| `project_property` | project-wide variable |
| `folio` | folio, in folio order (`pos` from 1), with its title block fields as columns |
| `folio_property` | custom title block variable of a folio |
| `element` | symbol placed on a folio: its label prefix and frozen-label flag |
| `element_info` | piece of symbol information (`name`, `value`, `show`) |
| `link` | cross-reference link of a symbol |
| `conductor` | wire: its two ends, number, formula, function, voltage, colour, section, cable |
| `terminal_strip`, `strip_terminal`, `strip_bridge`, `strip_bridge_terminal` | terminal strip, terminal, bridge, bridged terminal |

Every row is keyed by its item's uuid — a folio, symbol or wire keeps its row
when folios are reordered ([PR #1473](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1473)).
True/false values are stored as `0`/`1`. The format number is also in
`PRAGMA user_version`.

---

## 5. Reading the database yourself

Unzip `project.sqlite` and open it with any SQLite tool — the `sqlite3`
command line, DB Browser for SQLite, Python, LibreOffice Base:

```bash
unzip -o project.qetz project.sqlite -d extracted
sqlite3 extracted/project.sqlite ".tables"
sqlite3 extracted/project.sqlite \
  "SELECT e.uuid, i.value FROM element e
     JOIN element_info i ON i.element_uuid = e.uuid
    WHERE i.name = 'label' ORDER BY i.value;"
```

Without unzipping, from Python:

```python
import sqlite3, tempfile, zipfile

with tempfile.TemporaryDirectory() as tmp:
    zipfile.ZipFile("project.qetz").extract("project.sqlite", tmp)
    db = sqlite3.connect(f"{tmp}/project.sqlite")
    for folio, title in db.execute("SELECT pos, title FROM folio ORDER BY pos"):
        print(folio, title)
    db.close()
```

Two things to know:

- **Read, do not edit.** QElectroTech checks that the database and the folio
  files agree when it opens the file, and refuses it if they do not. Change a
  project in QElectroTech, or with a **[script](scripting)**.
- **This is not the database the parts list reads.** The views behind parts
  lists, the wiring list and summary tables (`element_nomenclature_view`,
  `wiring_list_view`…) belong to the working database QElectroTech builds
  when a project opens; they are not in the file. See
  **[The project database](project_database)**.

Other tools that take a `.qetz`:

- The command line: the exports and `--info` take a `.qetz` as they take a
  `.qet`, and `--resave` writes a `.qetz` when the output name ends in
  `.qetz`, a `.qet` otherwise — a way to convert in either direction:

  ```bash
  qelectrotech --resave old.qet new.qetz
  qelectrotech --resave project.qetz for-older-versions.qet
  ```

  See **[CLI Reference](cli_reference)**.
- The **[MCP server](mcp_server)** reads and writes `.qetz` (it converts
  through QElectroTech, so the first read of a big one takes as long as a
  save).

---

## 6. Opening big projects faster

### Folios built when they are first shown

Building a folio — creating every symbol, wire and text on it — is most of
the time a big project takes to open. Since
[PR #1468](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1468)
(and by default since #1472), QElectroTech reads every folio's title block
and data when a project opens, but builds a folio's drawing only when it is
needed:

- **opening** shows the first folio and builds it;
- **clicking a folio's tab** builds that folio the first time, together with
  the symbols on other folios that its cross-references and folio reports
  point to;
- **printing, exporting, and Search and replace** build every folio first;
- numbering, the wiring list export, and changing a folio's title, author
  or revision work from the project database, without building folios.

This works for `.qet` and `.qetz` alike, but **only for a file that gives
every folio, symbol and wire its own uuid** — anything saved by a recent
version. An older file opens with every folio built, as before, and the log
says why, for example:

```
Project opened with every folio built: a folio has no saved uuid
```

Saving it once with this version adds the uuids
([PR #1471](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1471)).

To build every folio on opening anyway — to compare, or if something looks
wrong — start QElectroTech with the environment variable
`QET_EAGER_FOLIOS=1`:

```bash
QET_EAGER_FOLIOS=1 qelectrotech project.qetz
```

The variable `QET_LAZY_FOLIOS=1`, which switched this on before #1472, no
longer does anything.

### What it gives

Measured in [PR #1472](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1472)
on a 136-folio project:

| | `.qet` | `.qetz` |
|---|---|---|
| Open | 23 s | 3.5 s |
| File size | 17 MB | 2.2 MB |

Saving a `.qetz` writes the folios you have not changed straight from the
file without building them. **The first save of a `.qet` as a `.qetz` builds
every folio once.**

### Pictures

- In a `.qetz`, each picture is an image file handed straight to its folio
  ([PR #1470](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1470)):
  a project with 140 MB of pictures opened in 3.8 s instead of 11.8 s.
  A `.qet` with pictures also opens faster: each picture is decoded once
  instead of twice.
- The pictures of one folio are decoded at the same time, one per processor
  core ([PR #1477](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1477)).
  A folio with 22 photos opened in 12.5 s instead of 21.3 s. A folio with
  only one picture gains nothing.
- A project saved before project uuids were stored no longer copies the whole
  file twice in memory while opening
  ([PR #1476](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1476)).

See **[Pictures on a sheet](pictures)** for what pictures cost in the file.

---

## 7. File type registration

| System | How `.qetz` is registered |
|---|---|
| Windows, installer | the installer associates `.qetz` with QElectroTech, like `.qet` |
| Windows, portable archive | `register_filetypes.bat` registers `.qetz` too — see **[Windows without admin rights](windows_without_admin)** |
| Linux | MIME type `application/x-qet-project+zip`, in the shared MIME file and the AppStream data |
| macOS | declared in the application's `Info.plist` |

Development builds from 13–14 October 2026 wrote the MIME type as
`application/x-qelectrotech-project+zip`
([PR #1483](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1483)
renamed it); those files still open, and the Linux MIME file recognises both.

---

## 8. Limits

- **QElectroTech 0.200.0 and older cannot open a `.qetz`.** Hand them a copy
  from **File → Save a copy for an older QElectroTech**.
- **A `.qetz` is not one text file.** To read or diff it by hand, unzip it:
  the folio files and `project.xml` are XML, the engineering data is in the
  database. For a single XML file, save a `.qet`.
- **Do not edit the inside of a `.qetz` by hand.** A database row with no
  item, or an item with no row, makes the file refused.
- **Blocks from a newer version or a fork are kept.** An XML block this
  version does not know, directly under the project or under a folio, is
  written back on every save, in `.qet`, `.qetz` and `.qetdb`, not dropped
  (#1724). Tags that earlier versions deliberately stopped writing are still
  dropped.
- The first save of a `.qet` as `.qetz`, printing, exporting and Search and
  replace still build every folio.

---

## 9. Recent fixes

- **Shapes and older versions.** A rectangle, ellipse, line or polygon that
  has no rotation or skew is saved again with its folio position in its
  coordinates (`x1`..`y2`), with no `posX`/`posY`, as QElectroTech 0.100 and
  scripts reading the `.qet` expect. Rotated or skewed shapes keep
  `<transform>` with `posX`/`posY`. Both forms are still read. (#2001)
- **Opening a project while another loads.** A project handed over, for
  example by a double-click in the Finder, while another is still loading now
  opens when that load is done instead of crashing. (#1984)
- **Opening projects with many symbols** is a little faster: the label prefix
  file `qet_labels.xml` is parsed once and read again only when it changes.
  (#1704)

---

## 10. Starting a project from a template

**File > New from template...** starts a new project from a saved one: its
title block, folio size, numbering and settings, and any folios it holds.

A template is an ordinary `.qet` project file. The list shows every `.qet` in
these folders, each marked with where it came from:

| In the list as | Folder |
|---|---|
| *(QElectroTech)* | the templates QElectroTech ships with it |
| *(My templates)* | `templates` in your QElectroTech data folder |
| *(Shared)* | the folder set by the `project-templates/shared-path` setting, for templates a team keeps on a shared drive |

The new project is an untitled copy: it has no file yet, so **Save** asks
where to put it, and it gets its own project uuid, so two projects made from
one template never look like the same project. A template with no folio gets
one empty folio, as **New** does.

QElectroTech ships one template, **IEC-A3**: A3 landscape, an ISO 7200 title
block, IEC wire, symbol and folio numbering, and the drawing standard set to
IEC (see [Revisions, document kinds and drawing standard](revisions_and_documents)).

To make your own, set up a project the way you start every job and save it as
a `.qet` file in your `templates` folder. When the list is empty, the message
names that folder's full path.

**Limits:** only `.qet` files are listed, not `.qetz` or `.qetdb`. The shared
folder has no settings page yet: set it in the [settings file](settings_file).
There is no command-line option.

Added in #2007.

## See also


- **[The project database](project_database)** — the working database built
  when a project opens, and what reads it
- **[Project XML](project_XML)** — the XML a `.qet` holds, and a `.qetz` holds
  in parts
- **[CLI Reference](cli_reference)** — `--resave`, exports, `--info`
- **[Pictures on a sheet](pictures)**
- **[FAQ](faq)**

> Checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: by hand: the **File type Save As starts on for a new project** list in *Settings → Configure QElectroTech → General → Projects*, with `.qetdb` ticked on. The greyed-out `.qetdb` entry and the fallback to `.qetz`, and which type the Save As dialog opens on, read from `generalconfigurationpage.cpp` and `projectview.cpp`, not run.
> Checked against build `b49ce16c4` on 2026-11-27 (read from source: the labels, menus and defaults in the sections added on 2026-11-27, checked against that build's source; not run).

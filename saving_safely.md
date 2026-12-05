# Saving safely: previous versions, locks and recovery

QElectroTech protects a project file in five ways. Each acts at a different
moment, and each has a setting or a dialog you can see.

| Moment | Protection | Section |
|---|---|---|
| Each save | The file as it was is kept as a previous version | [1](#1-previous-versions) |
| Opening a damaged file | The previous version, or what can be read, is offered | [2](#2-a-damaged-project) |
| Opening a project someone else has open | A warning, with read-only as the safe choice | [3](#3-two-people-one-project) |
| Saving over a file that changed on disk | A warning, with *Save as a copy* | [3](#3-two-people-one-project) |
| After a crash | The project as it was after its last edit is offered | [4](#4-after-a-crash) |
| Without a window | The same recovery from the command line | [6](#6-from-the-command-line) |

---

## 1. Previous versions

Before a project is saved, the file as it was is copied to a folder beside it,
named after the project with `-backups`. Only the newest copies are kept.

Set how many in *Settings → General → Projects*, **Previous versions kept when
saving a project**. **None** switches it off.

---

## 2. A damaged project

When a file cannot be read, QElectroTech does not just refuse it. The dialog
**Cannot open `<file>`** says why and offers, as buttons:

| Button | Offered when | Result |
|---|---|---|
| **Open the version saved `<date>`** | a previous version exists | the newest previous version opens |
| **Recover what can be read** | the file is a `.qetz` | what can be read from it opens |
| Cancel | always | nothing happens |

Either choice opens a **new project** named `<name> (recovered)`. The damaged
file is left as it is: it is never moved and never written. If nothing can be
recovered the dialog says so.

A file that changed on disk behind QElectroTech's back, with its content no
longer what was saved, gets its own question when it opens: **Go back to the
saved state** or **Open it with its changes**. Going back rebuilds the project
as it was saved; the file on disk is written only when you save.

For a `.qetdb`, damage inside the file is repaired before any of this applies,
see [the one-file project](qetdb_project_file).

---

## 3. Two people, one project

QElectroTech writes a lock file beside the project while it is open, named
`.~<file name>.lock` (for `plant.qetz`, `.~plant.qetz.lock`).

**Opening.** If another session holds the project, the dialog **Project in
use** says who has it open, on which computer, since when, and whether that
session was active in the last minutes. Your choices:

| Button | Meaning |
|---|---|
| **Open read-only** | Look at it without changing it. |
| **Open anyway** | Open it for editing next to the other session. |

**Saving.** If the file was changed on disk after you opened it, the save stops
with **File changed on disk**: *Someone else changed `<file>` on disk at `<time>`
since you opened it.*

| Button | Meaning |
|---|---|
| **Save as a copy** | Writes your version under another name and leaves their file alone. |
| **Overwrite** | Replaces their changes with yours. |

This is a safety net against a second person on a shared folder, not a merge:
nothing combines the two sets of changes.

The command line follows the same rule: `--resave` and `--set-titleblock`
refuse to write over a project another session has open, and say who has it.
Close it there, write to another file, or add `--ignore-lock` to write anyway.
Commands that only read a project never look at locks.

---

## 4. After a crash

Two separate mechanisms, in *Settings → General → Projects*:

| Setting | What it does |
|---|---|
| **Automatic backup of projects** | Backups made every few minutes (applied at the next launch). After a crash they are offered at the next start. |
| **Offer to restore automatic backups at start** | Unticked, the backups are kept but not offered; the status bar says how many there are, and they are offered again once it is ticked. |
| **After a crash, offer projects as they were after their last edit (experimental)** | While a project is open, a copy is kept in QElectroTech's data folder, saved after every edit. If QElectroTech does not close normally, the next start offers that copy with the recovery files. |

The last one loses nothing between backups, because it is written after each
edit, not every few minutes.

---

## 5. Starting where you left off

**Reopen the projects of the last session at start**, in the same settings
page, reopens every project that was open when you last closed QElectroTech.
Each project comes back on the folio it showed when you left, not on its
first folio. A folio that no longer exists is ignored. Added in #1788.

---

## 6. From the command line

Two of the rescues above have a command of their own, for a file that will
not open, a server without a screen, or a script:

| Command | What it does |
|---|---|
| `qelectrotech --recover <damaged.qetz> <output.qet>` | **Recover what can be read** from a damaged `.qetz`, written as a `.qet`, then lists what was left out. A `.qet` is plain text and is refused: it opens as it is, or can be fixed in a text editor |
| `qelectrotech --from-database <working-copy.sqlite> <output.qet>` | Writes a project from the working copy a QElectroTech that did not close normally left behind (section 4, the last setting) |

```console
$ qelectrotech --recover plant.qetz plant-recovered.qet
Recovered plant.qetz -> plant-recovered.qet
Left out:
  cannot unpack "folios/f68ce60f-13d0-514d-8342-1a15354a5319.xml": no error
  part "folios/f68ce60f-13d0-514d-8342-1a15354a5319.xml" is missing
  the project database does not match its folios: 50 folio rows, 49 expected
```

Here one folio of fifty was damaged: the other forty-nine are in
`plant-recovered.qet`. When nothing is left out it says `Nothing was left out.`
A `.qetz` whose zip index (at the end of the file) is gone cannot be read at
all: `Nothing can be recovered`, exit `1`; try **Open the version saved
`<date>`** from section 2 instead.

**Where the working copies are.** While a project is open in the window, its
working copy is a file `<random uuid>.sqlite` (with a `.lock` beside it) in
the folder `working-copies` of QElectroTech's data folder; the last setting of
section 4 only decides whether it is offered at the next start. Set the
environment variable `QET_WORKING_COPY_DIR` to keep them somewhere else.
Command-line runs make no working copy unless that variable is set. A copy
still there after QElectroTech has closed belongs to a session that did not
close normally.
Both commands exit with `0` when the file is written, `1` when it cannot be,
and `2` for missing arguments.

For a damaged `.qetdb`, see `--qetdb-repair` on
[the one-file project](qetdb_project_file#repair).

---

## See also

* [The one-file project, `.qetdb`](qetdb_project_file)
* [Project files](project_files)
* [Preferences reference](preferences)

> Checked against build `7d5728e20` on 2026-12-05 (by hand: `--recover` on a `.qetz` with one damaged folio, `--from-database` on a working copy left by a killed run, `--resave` over a locked file with and without `--ignore-lock`). Sections 1-5: checked against build `b49ce16c4` on 2026-11-27 (read from source).

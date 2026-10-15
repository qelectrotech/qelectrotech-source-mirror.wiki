# Saving and loading settings

QElectroTech's settings — everything in **Settings → Configure QElectroTech**, plus the 3D mouse bindings, the
keyboard shortcuts and the rest of what the program remembers between runs —
can be saved to a file and loaded back, all of them or only some parts. Use
it to:

- copy your setup to another computer, or to a colleague;
- keep a backup before trying out different settings;
- switch between several setups, for example one per customer's drawing
  standard;
- hand someone only your defaults for new projects, or only your toolbars and
  shortcuts, without the rest.

The two commands are at the bottom of the **Configuration** menu (*Settings*).
They were added in
[PR #1166](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1166),
asked for in
[discussion #610](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/610).
Saving only some parts came with
[PR #1410](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1410)
(merged 9 October 2026), from
[discussion #1405](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/1405).

---

## Saving

**Settings → Save settings as...** first asks which settings to save. All
three parts are ticked to begin with:

![The Save settings as... window: Settings to save, with three ticked boxes — toolbars, keyboard shortcuts, mouse and trackpad gestures; defaults for new projects; all other settings — and a note that collection folders are saved only when every part is ticked](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/settings-file-save-parts.png)

| Part | What it holds |
|---|---|
| **Toolbars, keyboard shortcuts, mouse and trackpad gestures** | the toolbars and their contents, keyboard shortcuts, the shortcut bar, the context toolbar, mouse and trackpad gestures — see **[Customising QElectroTech](customising)** |
| **Defaults for new projects: folio, title block, wires, numbering** | what **Settings → Configure QElectroTech → New project** sets: folio size, title block, wire properties, cross-references, folio reports, numbering |
| **All other settings: appearance, grid, language...** | everything else |

The folders of your symbol and title block collections are saved **only when
all three parts are ticked**, as the window says: they rarely exist on another
computer. **OK** is greyed out while nothing is ticked.

Then it asks for a file name and writes the settings to it. The file ends in
`.conf`; QElectroTech adds the extension if you leave it out.

The file is always a plain text *ini* file, whatever system it was saved on.
On Windows QElectroTech keeps its live settings in the registry, on Linux and
macOS in a settings file of its own, but a saved file loads on any of them.

## Loading

**Settings → Load settings...** asks for a `.conf` file. What happens next
depends on what the file holds.

**A complete file** (all three parts saved, or any file saved before
PR #1410):

1. a **Load settings** message warns that the file will **replace** your
   current settings, except the window layout and the list of recent files,
   and that QElectroTech will then close;
2. on **Yes**, closes every open project, asking to save any that have
   changes, as quitting does. Cancelling there leaves your settings untouched;
3. replaces the settings and closes QElectroTech.

**Start QElectroTech again** to use the loaded settings. It does not restart by
itself: each part of the program reads its settings when it starts.

**A file with only some parts** replaces those parts and **keeps every other
setting**. The message lists the parts the file holds before you answer
**Yes**. Then:

- if the file holds anything besides the defaults for new projects,
  QElectroTech closes as above, and you start it again;
- if it holds **only the defaults for new projects**, nothing closes: those
  are read again for each new project. A message says *The settings are
  loaded. They are used for the next new project.* Projects already open keep
  their own defaults.

Within each part it loads, loading **replaces, it does not merge.** A setting
of that part that is not in the file is removed, so it goes back to its
default. That is what makes switching between two saved setups clean: nothing
from the previous one is left behind.

A file that QElectroTech did not save is refused with *“…” is not a settings
file saved by QElectroTech*, and nothing changes. Each saved file carries a
marker for this check, so hand-made or renamed settings files are not
accepted.

**Older versions and part files.** A file with only some parts is marked so
that a QElectroTech from before PR #1410 refuses it: it would otherwise load
it as a complete file and lose every setting not in it. Complete files load in
either version.

---

## What is not in the file

Two kinds of settings describe the computer rather than how you want
QElectroTech to behave, so they are never saved, and loading a file keeps the
ones you have:

| Left out | Why |
|---|---|
| window and dialog sizes and positions, and the layout of the docked panels | they depend on this computer's screens |
| the recent files lists | the files are on this computer |

Everything else is copied as it is. That includes the **folders of your
collections**, such as the folder of your own symbol collection, in a
complete file; a file with only some parts never holds them. If the other
computer keeps those folders somewhere else, set them again in **Configure
QElectroTech** after loading.

Your **projects, symbols and title blocks are not settings** and are not in the
file. Copy your own collection folder separately; see
**[Collection browser](collection_browser)**.

---

## See also

- **[Preferences reference](preferences)** — what the settings themselves do
- **[Installing on Windows without admin rights](windows_without_admin)** — moving a portable copy to a new version
- **[CLI Reference](cli_reference)** — `QET_SETTINGS_DIR`, which keeps the live settings in a file in a folder of your choice

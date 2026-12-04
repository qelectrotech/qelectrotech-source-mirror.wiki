# Customising QElectroTech: shortcuts, toolbars and gestures

QElectroTech lets you set up the way you work with it: which key runs which
command, how big the toolbar buttons are and whether they show text, what
each toolbar holds, and which commands the right-drag gesture ring offers.
This page covers all of it. The ideas come from SolidWorks' *Tools →
Customize* window ([discussion #1319](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/1319)).

Everything here is a **personal setting**: it is stored with your
QElectroTech settings, never in a project, so a project you send to someone
opens with *their* toolbars and keys. Nothing changes for anyone who never
opens these pages — every default is what QElectroTech did before.

Every section below is in QElectroTech, merged on 6 and 7 October 2026.

| § | What you can change | Where | Since |
|---|---|---|---|
| 1 | Keys for every command; find a command by its key; copy the list | *Customize... → Shortcuts* | [#1326](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1326), 2026-10-06 |
| 2 | Toolbar icon size, text with the icons, lock the toolbars | *Customize... → Toolbars* | [#1327](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1327), 2026-10-07 |
| 3 | What each sheet editor toolbar holds; toolbars of your own | *Customize... → Toolbar contents* | [#1363](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1363), 2026-10-07 |
| 4 | The gesture ring's own commands; 4 or 8 directions | *Customize... → Mouse gestures* | [#1364](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1364), 2026-10-07 |
| 5 | All of the above in one window | *Settings → Customize...* | [#1365](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1365), 2026-10-07 |

*Customize...* is in the **Settings** menu of every QElectroTech window, and
these pages are only there: until 4 December 2026 they were also in
*Settings → Configure QElectroTech*, which now holds General, New project,
Export and Printing ([PR #2086](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2086)).
No setting moved or was reset. The S shortcut bar is customised in the same
window, on its own tab — see **[Drawing faster](drawing_faster)** §6.

---

## 1. Keyboard shortcuts

*Settings → Customize... → Shortcuts* lists
every command that can have a key, grouped by where it applies (*General*,
*Diagram editors* for the sheet editor, *Depth* for the depth
commands, and so on).

![The Shortcuts page with Ctrl+S typed in Search by key: only Save is left, in the File menu](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/customise-shortcuts-key-search.png)

| Column or control | What it does |
|---|---|
| **Action** | the command, with its icon |
| **Menu** | the menu the command lives in, read from the program itself, so you can tell two commands with the same name apart |
| **Shortcut** | the key. Click it and press the combination you want — no typing key names. The arrow at the end of the row puts that one command back to its default |
| *Filter shortcuts…* | narrows the list to commands whose name or key contains what you type |
| *All categories* | shows one group only |
| *All / Awarded exclusively / Unallocated only / Conflicts only* | all commands, only those with a key, only those without, or only keys used by two commands |
| **Search by key** | press a combination here and the list shrinks to the command that uses it. The quickest answer to "what does Ctrl+Shift+F do?" or "is F6 free?". The eraser button clears it |
| **Copy list** | copies the rows on screen to the clipboard, separated by tabs, so they paste straight into a spreadsheet or a document — a printable cheat sheet |
| **Reset everything** | every key back to its default |

A key already used by another command is shown, not silently taken: the row
says which command also uses it, and *Conflicts only* lists every clash.

**Every sheet editor command is listed.** Until early October 2026 about
forty commands had no entry at all, so they could not be given a key or
found by command search (Ctrl+Shift+M) — among them *Export in pdf*,
*Display the grid*, *View the guides*, the project commands
(*Project properties*, *Clean project*, *Export the wiring diagram*, the terminal strip commands), the window layout commands and most of
the *Help* menu. They are all there now. Only the choices inside a few small
submenus are left out (the text grid steps, *Display → Display*'s kinds
of items, the background colours).

Shortcuts you set are kept when QElectroTech is updated. For the keys
themselves and what needs no mouse, see
**[Keyboard-only control](keyboard_control)**.

---

## 2. How the toolbars look

*Settings → Customize... → Toolbars*:

| Option | Choices | Default |
|---|---|---|
| **Icon size** | *Default*, *Small (16 px)*, *Medium (24 px)*, *Large (32 px)*, *Very large (48 px)* | *Default* — the size your system style uses |
| **Buttons** | *Icon only*, *Text beside the icon*, *Text under the icon* | *Icon only* |
| **Lock the toolbars** (*lock the toolbars*) | on / off | off |

![Top: the default toolbars. Bottom: 32 px icons with text under them, locked, so no grab handles](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/customise-toolbar-options.png)

The settings apply to the sheet editor, the element editor and the title
block editor. **OK applies them at once** to every one of those windows
already open.

**Locking** stops a toolbar from being dragged out of place by accident —
the grab handles disappear. Panels such as *Collections* are not affected.

**Showing or hiding a toolbar** stays where it always was: right-click any
toolbar (or *Settings → Display*) and tick or untick it.

Larger icons and text make the toolbars wider; anything that no longer fits
goes behind the **»** button at the end of a toolbar.

---

## 3. What each toolbar holds

*Settings → Customize... → Toolbar contents* chooses the buttons on each toolbar of the sheet editor.

![The Toolbar contents page: the Tools toolbar cut down to Copy, Paste, a separator and Fit in view; the list of available commands on the left](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/customise-toolbar-contents.png)

1. Pick the toolbar under **Toolbar** (*Tools*, *Display*,
   *Diagram*, *Add*, *Depth*, or one of your own).
2. The right-hand list, *In the bar, in order*, is what the toolbar shows. The left-hand list, *Available commands*, is every command you can add; type in *Search for a command* to narrow it. Hover over a command to see its description.
3. Add a command by **dragging** it to the right, **double-clicking** it, or
   selecting it and pressing **Add →**.
4. Remove one with **Delete**, a double-click, or **← Remove**.
5. **Separator** puts a dividing line after the selected button.
   **Move up** / **Move down**, or dragging within the list, change the order.
6. **OK** — the toolbars of every open sheet editor change at once.

| Button | Does |
|---|---|
| **New bar…** | asks for a name and adds an empty toolbar of your own. It appears at the end of the top toolbar row; drag it where you want it like any toolbar |
| **Rename…** | renames one of your own toolbars |
| **Delete the bar** | deletes one of your own toolbars (the five built-in ones cannot be deleted, only emptied) |
| **Default values** | gives the shown toolbar its original buttons back; your own toolbar is emptied |

![The main toolbar reduced to copy, paste and fit in view, and a toolbar of one's own at the end of the row with Conductor color, line and rectangle](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/customise-toolbar-result.png)

**What you can put on a toolbar:** every sheet editor command listed in
*Shortcuts* (§1), the depth commands, and your stored scripts
(**[Script buttons](script_buttons)**) — a script you use every day can sit
on the main toolbar instead of only in the *Scripts* toolbar. Four buttons
are controls rather than commands: *Handle size*,
*Text grid*, *Sheet background color* (sheet
background colour) and *Conductor color* (wire colour). Each of
those can be on **one toolbar at a time**, so it is offered only while it
is on none; take it off one toolbar to move it to another.

*Handle size* (shown as **Handles :** on the *Display* toolbar by default)
sets how big the grab handles of the selected item are drawn: **x 0.25**, **x 0.5**, **x 0.75**,
**x 1** (the default), **x 2** or **x 3**. The change reaches every open
sheet at once. The three smaller sizes
([PR #1398](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1398),
merged 2026-10-08) leave more of the drawing visible while you place texts
with the mouse, at the cost of a smaller target to grab. The choice is not
kept: each new editor window starts at x 1. The element editor's handles are
not affected.

![The Handles selector open, offering x 0.25, x 0.5, x 0.75, x 1 (current), x 2 and x 3](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/customise-handle-size.png)

**Good to know:**

- A separator at the very start or end of a toolbar, or two in a row, is not
  drawn.
- A command that no longer exists in your version (a script you deleted, a
  command from a newer version) is skipped on the toolbar, and still listed
  by its internal name on this page so that saving does not drop it.
- The *Scripts* toolbar is not on the list: it always shows every stored
  script.
- Only the sheet editor's toolbars, for now. The element editor and title
  block editor keep theirs.

---

## 4. The gesture ring's commands

Right-dragging on a sheet opens a ring of commands
(**[Drawing faster](drawing_faster)** §10). Until you set it here, the ring
shows the first eight commands of the **S** shortcut bar. This page gives
the ring its own commands, and a choice of four or eight directions.

*Settings → Customize... → Mouse gestures*:

![The Mouse gestures page: 4 directions, the ring for an empty sheet with Zoom In at the top highlighted, the list of available commands on the left](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/customise-gestures-page.png)

| Control | Does |
|---|---|
| **Directions** | *8 directions* (the default) or *4 directions*. Four big wedges are easier to hit without looking; eight hold more commands |
| **Context** | which ring you are editing: *Sheet, nothing selected*, *Selected elements* (symbols, texts or shapes selected), *Selected conductors* (only wires selected) — the same three situations as the shortcut bar |
| the ring | click a direction to select it (or use the arrow keys); its command's name shows underneath |
| **Placer →** | puts the command selected on the left into the selected direction. **Dragging** a command onto a direction, or double-clicking it, does the same |
| **Clear the direction** | leaves that direction empty; **Delete** does the same |
| **Same as the shortcut bar** | gives this context's ring back to the shortcut bar's list |

Each command stays in the direction you put it in: up is up, whatever else
you change. A direction can be empty — dragging that way runs nothing. A
command already on the ring moves when you place it again, so it is never
there twice.

![A four-direction ring on a sheet: zoom in at the top, Select All on the right highlighted, zoom out at the bottom, fit in view on the left](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/customise-gestures-ring4.png)

**Until you change a context's ring, it keeps following the shortcut bar**,
exactly as before: the first four or eight of the bar's commands, clockwise
from the top. The line under *Context* says which applies: *This ring follows the shortcut bar* or *Custom ring for this context*.

Turning gestures on or off is still on the *General* page: *Right-button mouse gestures* (see **[Preferences reference](preferences)**).

---

## 5. The Customize window

**Settings → Customize...** brings every page above
into one window, one tab each, in the order SolidWorks uses:

| Tab | Section |
|---|---|
| **Toolbars** | §2 |
| **Toolbar contents** | §3 |
| **Shortcut bar** | [Drawing faster](drawing_faster) §6 |
| **Shortcuts** | §1 |
| **Mouse gestures** | §4 |

![The Customize window, Toolbars tab open](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/customise-window.png)

It opens three ways: the *Configuration* menu, **right-clicking any toolbar**
(it is the last entry, under the list of toolbars and panels), and command
search (Ctrl+Shift+M, type *Customize*). **OK** applies every tab;
**Cancel** throws away the changes on all of them.

The tabs are the same pages *Configure QElectroTech* shows, and they stay
there too; use whichever you prefer.

---

## Keeping and moving your setup

All of this is saved with your other settings, so *Settings →
Save settings as...* writes your
keys, toolbar contents and gesture rings to a file, and *Load settings...* loads them on another computer. Toolbar **positions** are not
in that file — they belong to the screen they were arranged on (see
**[Saving and loading settings](settings_file)**).

For the curious, the keys in the settings file:

| Setting | Key |
|---|---|
| a command's key | `shortcuts/<command id>` |
| icon size, button style, lock | `toolbars/icon_size`, `toolbars/button_style`, `toolbars/locked` |
| a toolbar's contents | `diagrameditor/toolbars/<toolbar>` |
| your own toolbars | `diagrameditor/custom_toolbars/names`, `.../titles` |
| gesture rings | `diagrameditor/gestures/canvas`, `.../selection`, `.../conductor`, `.../directions` |

A setting left at its default is not written, so a later version's new
defaults still reach you.

## Not covered

- **Menus cannot be customised** (hidden, reordered or renamed). This was
  considered and set aside: a moved or hidden item would make every "go to
  *Project → …*" instruction on this wiki and the forum wrong for that user,
  and every command is already reachable by command search, a key, a
  toolbar or a gesture.
- The element editor's and title block editor's toolbar **contents**
  (§3 is the sheet editor only).

## See also

- **[Drawing faster](drawing_faster)** — the S shortcut bar, command search,
  the gesture ring itself
- **[Keyboard-only control](keyboard_control)** — the default keys
- **[Preferences reference](preferences)** — every settings page
- **[Script buttons](script_buttons)** — stored scripts, which can go on any
  toolbar (§3)

> Checked against build `7d5728e20` on 2026-12-05 (by hand): Settings > Customize... holds the Toolbars,
> Toolbar contents, Shortcut bar, Shortcuts and Mouse gestures tabs, and Settings > Configure QElectroTech
> only General, New project, Export and Printing. Only the menu routes were rechecked in this build.

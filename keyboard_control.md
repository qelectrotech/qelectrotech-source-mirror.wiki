# Keyboard-Only Control (Mouseless QET)

Everything on this page was checked directly against the source
(`ShortcutManager`'s registry, the menu-construction code, and the
diagram/element editors' `keyPressEvent()` handlers), not assumed from the
UI. Where a table gives a key combination, it's the platform-neutral Qt
default, written as **Ctrl** — Qt maps that to **Cmd** automatically on
macOS, so read every "Ctrl" below as "Cmd" there. A few entries genuinely
vary by OS/desktop rather than just the Ctrl→Cmd swap; those are called out
individually instead of guessed. Every shortcut here is also rebindable,
see [Changing a shortcut](#changing-a-shortcut) below.

## Placing a new element from the keyboard

Placing a symbol used to be the one thing that needed a mouse: the only way
to put a catalog symbol on a sheet was to drag it from the Collections panel.
It no longer is:

| To | Do |
|---|---|
| Place a symbol from the Collections panel | select it (Tab into the panel, arrow keys, or type in the search box) and press **Enter**: the symbol attaches to the cursor. Double-click does the same. |
| Place the last symbol again | **A** |
| Pick a symbol at the cursor by name | **Insert** opens a picker; type part of the name and press **Enter** |

A preference makes double-click open the element editor again, as it used
to (**[Preferences reference](preferences)**, §1, *Interface*). Full details, including where the attached
symbol lands and how to cancel it, are on **[Drawing faster](drawing_faster)**.

If the element is **already somewhere in the project**, copying and pasting
it also works entirely from the keyboard — see [Duplicating an existing
element](#duplicating-an-existing-element-without-a-mouse) below.

Once an element is already on a diagram, everything below applies —
selecting, moving, rotating, editing, wiring and deleting existing elements
is fully keyboard-driven.

## Navigating menus without a mouse

Every top-level menu has a mnemonic (the underlined letter, visible once
you press **Alt**):

| Menu | Key |
|---|---|
| File | Alt+F |
| Edit | Alt+E |
| Project | Alt+P |
| Display | Alt+A |
| Windows | Alt+N |
| Settings | Alt+S |
| Help | Alt+H |

Once a menu is open: **↓/↑** moves between items, **→** opens a submenu,
**←** or **Esc** closes one level, **Enter** activates the highlighted item.
Typing a letter jumps to the next item starting with it.

**F10 also opens the menu bar** — the key most people reach for out of
habit on Windows. It's a convenience on top of `Alt`, not a separate
mechanism: both end up focusing the same menu bar, and everything above
about arrow keys and mnemonics applies either way. Covers the diagram
editor and the title block editor; the element editor doesn't have this
shortcut, since it doesn't build its window the same way.

This works even in a completely fresh session with nothing configured —
verified by driving a real headless build through exactly this sequence
(`Alt+P`, repeated `Down`, `Enter`) to trigger a menu action with no mouse
input at all.

## Working with what's already on the diagram

This is the part that's fully keyboard-capable today. With the diagram
canvas focused (click into it once, or Tab to it from another widget):

| Action | Key |
|---|---|
| Select the next item (wraps, starts from nothing selected) | Tab |
| Select the previous item | Shift+Tab |
| Select everything | Ctrl+A |
| Deselect everything | your platform's standard "deselect" key (`QKeySequence::Deselect` — varies by OS/desktop, check the Shortcuts page below for yours) |
| Invert the selection | Ctrl+I |
| Move selection by one grid step | Arrow keys |
| Move selection by the *fine* grid step | Ctrl+Arrow keys (Alt+Arrow before [PR #1395](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1395)) |
| Rotate selection | Space |
| Rotate the whole group as one | Shift+Space |
| Re-orient selected texts | Ctrl+Space |
| Mirror selected elements left to right / top to bottom | M / F — but see the note below the table |
| Delete selection | Delete |
| Edit selected item's properties | Ctrl+E |
| Reset selected conductors' paths | Ctrl+K |
| Cut / Copy / Paste | Ctrl+X / Ctrl+C / Ctrl+V |
| Paste element information (copy one element's details onto the selected ones, see **[User manual](user_manual)**), in **Edit → Paste special** | none by default — assign one in the shortcut settings (Ctrl+Shift+V is taken by *Paste at the original position*) |
| Duplicate selection, offset by a configured spacing/direction | Ctrl+D |
| Choose that spacing and direction (**Edit → Configure duplication...**), without duplicating | Ctrl+Shift+D |
| Undo | Ctrl+Z |
| Redo | your platform's standard "redo" key (`QKeySequence::Redo` — Ctrl+Y on Windows, Ctrl+Shift+Z on most Linux desktops) |
| Find / Search & Replace | Ctrl+F |
| Jump to an element on the current sheet: type part of its label or information, Enter selects it and scrolls to it. The same popup also goes to a cell such as `B13` or `4-B7` — see **[Finding your place on a sheet](navigating_folios)** | Ctrl+G |

**M and F (mirror) only work once the two commands are on a toolbar.** In
development builds as of 15 October 2026 *Horizontal mirror* and *Vertical
mirror* are in the selection's right-click menu but not in the **Edit** menu,
and a key does nothing for a command that is in neither a menu nor a toolbar
(fixed by [PR #1486](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1486), not merged yet).
Add them to a toolbar under *Settings → Customize... → Toolbar
contents* (see **[Customising](customising)**, §3) and M and F work; see
**[User manual](user_manual)**, *Mirroring*.

**Grid step size is configurable** — *Settings → Configure QElectroTech → General* has both the normal arrow-key step and the
Ctrl-modified fine step (1–30 and 1–9 respectively; the fine step's box is
still titled *Keyboard movement with the ALT key*). If arrow-key movement
feels too coarse or too fine, that's the page to change, not a code
limitation.

**Arrow keys and the details that used to go wrong:**

* **A symbol's text moves the way the key points.** The step was added to the
  text's position in its symbol's own coordinates, so with the symbol turned by
  90° *Left* moved its text down, and at 180° every key went the wrong way. The
  step is now turned into the symbol's coordinates, so a text moves the way the
  key points whichever way its symbol is turned (#1830).
* **A cable line selected on its own moves.** It did not move with the arrow keys
  unless a symbol was selected with it. One undo takes the movement back
  (#1848).
* **The crosshair stays on one point.** With *Display → Folio-wide crosshair* on,
  the crosshair after an arrow-key move used to jump from one item to another
  between presses, stood on a text's top left corner, and was pulled back to the
  mouse after every press. Now it stays on the leftmost selected symbol, on the
  terminal nearest where it was; without a selected symbol, on the leftmost other
  item; on a text, on the text's middle. It stays there until the mouse itself
  moves (#1779). While you move or place a symbol it stands on the symbol's
  **insertion point**, wherever you grabbed it, also with the arrow keys. A press
  beside one of its terminals (within a grid step, outside the terminal's own
  area, where a press draws a wire) makes that terminal the reference instead: the
  crosshair stands on it while the symbol moves, and it gets a small ring while the
  symbol stays selected. The terminal help lines across the sheet are left out
  while the crosshair is shown (#1800).
* **Move by the grid step instead.** Tick **Move by the grid step instead (Display
  > Grid step)** (*Settings → Configure QElectroTech → General*, tab **Grid +
  Keyboard**, group **Keyboard movement**; off by default) and the arrow keys move
  by the sheet's grid step, for example 5 on the fine grid, instead of the fixed
  step. While it is ticked the two fixed-step boxes are disabled (#1779).

Text-alignment inside a selected text group is also keyboard-driven:
**Alt+Left/Up/Right** sets left/center/right alignment when exactly one
text group is selected. It was Ctrl+arrow before
[PR #1395](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1395)
(merged 2026-10-08), which swapped the two so that Ctrl+arrow is the fine
movement in both the sheet editor and the element editor.

**The keyboard-raised context menu (the Menu key, or Shift+F10) now shows
the real, per-selection menu** — the same one a right-click gives, aimed at
the selection rather than the middle of nowhere. It used to fall back to a
generic, mostly-greyed-out Undo/Redo/Cut/Copy/Paste/Delete/Select-All menu
regardless of what was selected, which made most of this page's own
per-item actions unreachable without a mouse. Fixed at the source: a
keyboard-raised event now builds the sheet's own menu directly instead of
asking whichever item has focus for its default one.

## Where things are in the Edit menu

The Edit menu had grown back to 40 entries and ran off a laptop screen. Four
more families now sit one level down, as **Selection**, **Group**, **Align** and
**Depth** already did (#1849). Every command keeps its shortcut and its place in
the toolbars and right-click menus; only its place in the menu bar changed. The
menu goes from 40 entries to 29, and *Edit the selected item* sits directly above *Delete*.

| Submenu | Holds |
|---|---|
| **Paste special** | Paste at the original position, Paste element information |
| **Rotate and mirror** | Rotate, Rotate the group, Horizontal mirror, Vertical mirror |
| **Texts** | Choose texts orientation, Place symbol texts, Reference destination..., **Keep texts clear of wires...**, then Copy text format and Apply text format |
| **Symbols** | Replace the symbols..., Show as a dot, Find in the panel, Relay contact display... |
| **Selection** | Select All, Select none, Select all conductors, Select all text fields, Select the same symbols, and the **Selection filter** submenu |

The **Add** and **Tape measure** submenus no longer show a radio button in front
of each tool. The tools are checkable actions in an exclusive group, which keeps
the toolbar button of the tool in use pressed. A menu draws such actions with a
radio button, but the menu closes on the click that picks a tool, so it never
showed anything useful (#1873). The structure box tool (*Add a structure box*) is
also on the **Add** toolbar now, right after *Add a generic device…*. A toolbar
you saved yourself keeps its contents; add the tool in the toolbar settings
(#1874).

## Adding shapes and text to a diagram

**Edit → Add** is a submenu holding every drawing tool that used to
be toolbar-only: text field, image, PDF (where compiled in), line,
rectangle, ellipse, arc, polyline, curve, and terminal strip. Reach it with
`Alt+E` then `→` to open the submenu, arrow keys to pick a tool, `Enter` to
activate it. The automatic-conductor-break toggle sits in **Project**,
beside the automatic-conductor setting it pairs with.

**This gets you to the tool, not through it.** Activating "Add a
line" arms the tool the same way clicking its toolbar button would — but
drawing the actual line still means clicking points on the canvas. Nothing
here adds coordinate entry; it closes the "I can't even start this tool
without a mouse" gap, not the "draw entirely by keyboard" one. See [What
still needs a mouse](#what-still-needs-a-mouse) below.

## Duplicating an existing element without a mouse

If the element you want is already on a diagram somewhere, there are two
keyboard paths to a second copy — distinct from the Collections-panel gap
above, which is specifically about an element's *first* appearance in a
project. Which one to reach for depends on whether you're placing one copy
somewhere specific, or stamping out a row of identical ones.

**Ctrl+V — one copy, positioned by eye:**

1. Select the source (Tab-cycle to it, or however you'd normally select it)
   and **Ctrl+C**.
2. **Ctrl+V.** The pasted copy appears under the *cursor position* and
   follows it — this is the one place in this path where the mouse still
   matters for positioning, but not for triggering the action.
3. **Enter or a left click drops it** where it currently sits; **Escape or
   a right click cancels**, leaving nothing behind — not even an undo step.

If you don't move the mouse between steps 2 and 3, the copy simply drops
wherever it happened to appear, which is enough to duplicate something
without ever touching the mouse for anything but its ordinary role in
step 1's selection. This is the same commit/cancel pair as every other
placement tool in QET (right-click-to-cancel is the older convention;
Escape works too here).

**Locking an axis while the paste follows the cursor.** While the pasted copy is
on the cursor, two keys keep it in line with where it came from:

| Key (default) | Does |
|---|---|
| **X** — *Lock X axis (paste mode)* | keeps the copy at the **X** coordinate it had on the sheet it was copied from, so it moves only along Y. A dashed vertical guide shows the line |
| **Y** — *Lock Y axis (paste mode)* | keeps the **Y** coordinate, so it moves only along X. A dashed horizontal guide shows the line |
| **X** and **Y** both | snaps the copy back to its exact original position, with both guides shown |

Press an active key again to unlock that axis. The guides go away when you place
or cancel the paste. This is how you paste a symbol onto another sheet at the
same place, or in line with the original. Both are commands on the Shortcuts page
(*Diagram editors*), so the keys can be changed; they act only while a paste is
being placed. **Edit → Paste special → Paste at the original position**
(Ctrl+Shift+V) puts the copy at its original position at once. Added in #1899.

**Ctrl+D — a row of copies, no mouse at all:**

1. Select the source and press **Ctrl+D**.
2. **The first time**, a small dialog asks for a spacing (in grid steps)
   and a direction — up, down, left or right. Confirm it, and the copy
   lands immediately at that offset — no follow-the-cursor step, unlike
   Ctrl+V.
3. **Every later Ctrl+D** reuses that spacing and direction silently, no
   dialog, and continues from the copy you just placed rather than the
   original — hold Ctrl and tap D a few times to lay out an evenly-spaced
   row or column.

To change the spacing or direction later, press **Ctrl+Shift+D** or use **Edit →
Configure duplication...**. It reopens the same dialog (titled *Duplicate*)
without duplicating anything itself, and works with nothing selected. It briefly
had a second command, *Duplicate with another spacing...*, that opened the same
dialog and then made a copy; that was removed in #1785, before any release had
it.

**Repeat the move you give the copy.** Tick **Repeat the move of the copy** in
that dialog and Ctrl+D works like a drawing program's duplicate. The first copy
lands 4 grid steps right and down. Move that copy with the mouse or the arrow
keys, and every next Ctrl+D repeats the move. The spacing in the dialog is then
not used. The move you gave is kept in the settings, so it applies to every
project and sheet and survives a restart. It is off by default, and nothing is
written to the settings while it is off. Each Ctrl+D is still one undo step.
Added in #1784 (from discussion #1782).

**A copy that follows the mouse.** Tick **Duplicate: the copy follows the
mouse until a click** (*Settings → Configure QElectroTech → General*, tab
**Mouse and input**, group **Drawing and moving**) and Ctrl+D hangs the copy on
the mouse, as a paste does, instead of stamping it at the configured spacing.
Enter or a click puts it down. The stamping stays the default. A second setting in
the same group, **Dragging with Ctrl held copies the selection**, does the same
for a Ctrl drag (see [Mouse modifiers](mouse_modifiers) §2). Cable lines are
copied with the selection. Added in #1870.

The offset is always exact — a plain multiple of the grid step in one
axis, never a value that drifts off-grid regardless of where the original
sits.

## File and window management

| Action | Key |
|---|---|
| New project | Ctrl+N |
| Open project | Ctrl+O |
| Save / Save As | Ctrl+S / Ctrl+Shift+S |
| Close project | your platform's standard "close" key (`QKeySequence::Close` — usually Ctrl+W) |
| Print | Ctrl+P |
| Quit | Ctrl+Q |
| Add a sheet | Ctrl+T |
| Sheet properties | Ctrl+L |
| Export as images | Ctrl+Shift+X |
| Next / previous project window | your platform's standard window-switch keys (`QKeySequence::NextChild`/`PreviousChild`) |
| Toggle full screen | Ctrl+Shift+F |

## The Collections panel

The search field at the top (**Search...**) filters the tree live as
you type — it's a normal `QLineEdit`, reachable by Tab, and it matches
elements' *display names*, not their filenames (searching `bobine3` won't
find "Coil", searching `coil` will). Arrow keys move through the filtered
tree once it has focus.

The search gives one flat list, best match first, and **Enter** on a result
attaches it to the cursor for placing — see
[Placing a new element from the keyboard](#placing-a-new-element-from-the-keyboard)
above.

## Element Editor (editing a symbol's own drawing)

| Action | Key |
|---|---|
| New / Open / Save / Save to a file | Ctrl+N / Ctrl+O / Ctrl+S / Ctrl+Shift+S (*Save as* has no key) |
| Open from file | Ctrl+Shift+O |
| Select all / Deselect all / Invert selection | Ctrl+A / Ctrl+Shift+A / Ctrl+I |
| Cut / Copy / Paste | Ctrl+X / Ctrl+C / Ctrl+V |
| Paste in area | Ctrl+Shift+V |
| Edit names / Edit author | Ctrl+E / Ctrl+Y |
| Delete | Delete (Backspace on macOS) |
| Close this editor | Ctrl+Q (Ctrl+W on macOS) |
| Rotate / Rotate (fine increment) | Space / Ctrl+Space |
| Flip | F |
| Mirror | M |
| Zoom in / out / fit / original | your platform's standard zoom keys, Ctrl+9 / Ctrl+0 |
| Undo / Redo | Ctrl+Z / your platform's standard "redo" key |

Drawing the symbol's own graphics (lines, rectangles, terminals) still
means placing points with the mouse — there's no coordinate-entry or
keyboard equivalent for that, same gap as element placement above.

## Title Block Editor (editing a .titleblock template)

Same shape as the Element Editor: Ctrl+N/O/S/Shift+S/Q for
file management and quit, Ctrl+X/C/V for clipboard, Ctrl+Z for undo (and
your platform's standard "redo" key), plus template-specific actions —
**Ctrl+K** splits a cell, **Ctrl+J** merges selected cells, **Ctrl+T** edits
logos, **Ctrl+Y** edits cell info, zoom on Ctrl+9/Ctrl+0 and your
platform's standard zoom-in/out keys.

## Commands at the cursor

The full description is on **[Drawing faster](drawing_faster)**.

| Action | Key | Pull request |
|---|---|---|
| Place the last symbol again | A | [PR #1042](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1042) |
| Element picker at the cursor: type a name, Enter places it | Insert | [PR #1052](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1052) |
| Shortcut bar: commands for the selection, plus the picker | S | [PR #1053](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1053) |
| Repeat the last drawing or placing command | Enter (on the sheet) | [PR #1056](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1056) |
| Search every command by name and run it | Ctrl+Shift+M | [PR #1049](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1049) |

Command search makes every command reachable without knowing its menu, and
lists each command's own key next to it.

## Changing a shortcut

*Settings → Customize... → Shortcuts* lists every
registered shortcut in this app as a keyboard-navigable tree (arrow keys to
move, Tab into a row's key-capture field, then just press the combination
you want — no typing the key names out). **Reset everything** clears every customisation back to the defaults in the tables above;
each row also has its own reset. A conflict (two actions bound to the same
combination) is flagged, not silently allowed, and the page's quick filter
can narrow the list to conflicts only.

Two helpers on the same page: **Search by key** —
press a combination and the list shows only the command that uses it — and
**Copy list**, which copies the list to paste into a spreadsheet as a
printed cheat sheet. Every command of the sheet editor's menus and toolbars
is on the page, each with the **Menu** it lives in. More on
**[Customising QElectroTech](customising)**.

## What still needs a mouse

Stated plainly rather than left for you to discover:

- **Drawing** a line, rectangle, polygon or terminal — reaching the tool is
  keyboard-driven (**Edit → Add**, above), but placing its points on
  the canvas isn't, in a diagram or inside the Element Editor's own symbol
  canvas.
- **Resizing** a shape via its handles, in either editor.
- **Drag-to-connect** a conductor between two terminals (routing an
  *existing* conductor's path, once drawn, is keyboard-driven — see the
  table above).

Everything else on this page is real, verified keyboard control, not a
roadmap.

## See also

- **[Customising QElectroTech](customising)** — keys, toolbars and gestures

- **[Symbols already on the sheet](placed_symbols)** — commands that act on placed symbols

- **[Mouse modifiers](mouse_modifiers)** — the other half: what Shift,
  Ctrl and Alt change while you drag with a mouse

- **[3D mouse](3d_mouse)** — binding a SpaceMouse's buttons to these same
  commands
- **[Preferences reference](preferences)** — the Shortcuts page (§4) and
  the grid/keyboard-nudge settings (§1) referenced above.
- **[Tips & Tricks](tips_and_tricks)** — general workflow tips, including
  its own shortcut list; this page is the one checked directly against the
  source.
- **[JavaScript Scripting](scripting)** — if you're avoiding the mouse to
  script a repetitive task rather than to work interactively, this may be
  a better fit than any keyboard shortcut.

> Checked against build `7d5728e20` on 2026-12-05 (by hand): Settings > Customize... holds the Toolbars,
> Toolbar contents, Shortcut bar, Shortcuts and Mouse gestures tabs, and Settings > Configure QElectroTech
> only General, New project, Export and Printing. Only the menu routes were rechecked in this build.
> The labels, menus and defaults in the sections added on 2026-11-27 were read from the source of
> build `b49ce16c4`, not run.

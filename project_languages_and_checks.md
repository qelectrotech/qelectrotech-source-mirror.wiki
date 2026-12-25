# Project languages, cell numbering and duplicate checks

Project-level features added between 15 October and 17 December 2026.

| Feature | Section |
|---|---|
| Show a project in several languages | [1](#1-project-languages) |
| Choose which corner the cells are counted from | [2](#2-order-of-columns-and-rows) |
| Find labels used twice | [3](#3-finding-duplicate-signals-and-components) |
| Run every check at once in the Check panel | [4](#4-the-check-panel) |
| Wires that go nowhere | [5](#5-open-wire-ends) |
| Wires of different potential types on one potential | [6](#6-potential-types) |
| Keep check choices, switch checks off, accept findings per project | [7](#7-check-settings-of-a-project) |
| Nine more checks: loose contacts, unlabelled devices, PLC addresses, strips, cables, free terminals, interlocks, wire sizes, RCDs; fixes from the context menu | [8](#8-nine-more-checks-and-their-fixes) |

---

## 1. Project languages

*Project → Project languages...* opens **Project languages**. You add
languages to a project, collect the words drawn in it, type (or import) the
translation of each, and show a folio in any of them. **The folios keep their
own text; only what is shown and printed changes.**

| Control | Does |
|---|---|
| **Show the folios in** | Chooses the language displayed. The source language is listed as `<code> (as drawn)`. |
| **Add language...** | Asks for a language code such as `de`, `fr` or `pt-BR`. A code that is unusable or already there is refused. |
| **Remove language** | Removes the language of the selected column and all its words, after a confirmation. |
| **Collect texts of the project** | Adds every text of the project to the table that is not there yet, and says how many were new. |
| **Add text...** | Adds a text that is not collected, such as a column title of a table. |
| **Export CSV...** | Writes the table to a CSV file for a translator. |
| **Import CSV...** | Reads the translations back and says how many were imported. |

The table's first column, **Text as drawn**, is the key; there is one further
column per language. Table headings and table cells are translated too.

A workflow that works:

1. *Add language...* `de`.
2. *Collect texts of the project*, then *Add text...* for table column titles.
3. *Export CSV...*, send it to the translator, *Import CSV...* the result.
4. Choose `de` under **Show the folios in**.

---

## 2. Order of columns and rows

In **Project properties → General**, **Cell numbering starts from:** chooses
the corner the cells are counted from: **Top-Left** (the default), **Top-Right**,
**Bottom-Left** or **Bottom-Right**. Column numbers and row letters on the
border follow it, and so do the **cross-references** and *Jump to cell*, which
use the same count. This replaces the old reverse column / row switches.

Changing the corner opens every sheet of the project once, so that each symbol's
cell is counted from the new corner at once: *Jump to element*, the reports and
`--query` show the new cells even for sheets you had not opened. On a large
project the **OK** takes a moment. Nothing happens until the corner is changed,
and files save exactly as before. Fixed in #2101.

Under the IEC drawing standard the row letters skip I and O; see
[Revisions, document kinds and drawing standard](revisions_and_documents#8-the-projects-drawing-standard).

---

## 3. Finding duplicate signals and components

*Project → Find duplicate signals and components...* reads every folio and
lists each label used more than once.

* **Duplicate signal: `<label>`** and **Duplicate component: `<label>`** are
  the groups; under each, one row per occurrence with its sheet and its x, y
  position.
* Click an occurrence to **select it and show it on its sheet**.
* Occurrences in one group belong to one signal; the group is shown as *Group n*.
* **Case-sensitive comparison**: unticked, labels that differ only in case, such
  as `K1` and `k1`, count as duplicates.
* **One designation is one device; report different part numbers**: ticked,
  one label in one place counts as one device, and only different part
  numbers are reported. See [Symbols and parts](symbols_and_parts).
* **Refresh** after editing the project. The dialog says *No duplicate signals
  or components found.* when the project is clean.

The `qet` MCP server counts duplicate labels **per plant and location**. See [MCP server](mcp_server).

---

## 4. The check panel

**Project → Check project** opens the **Check** panel under the folios and runs every check at once. **Display > Check** shows or hides the panel without running anything. **Run checks** runs them again; it only reports and never edits the project. The panel does not update by itself, so press **Run checks** again after a change. To hear about a mistake as you make it, see [section 9](#9-checking-while-you-draw).

![The Check panel with the Run checks and Options buttons, the line 460 finding(s), and the checks listed with their counts: Duplicate signals and components (19), Open wire ends (4), Symbols with no wire (10), Device types (7), Symbols with no part number (395); checks with nothing found carry a tick](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/checks-panel.png)

Findings are listed by check, each with its **Folio** and **Cell**. Double-click a finding to go to its folio: the panel zooms in and selects the symbol, wire or text.

| Check | Finds |
|---|---|
| **Duplicate signals and components** | Labels used more than once (section 3). |
| **Potential types** | Wires of different types on one potential (section 6). |
| **Open wire ends** | Wires that go nowhere (section 5). |
| **Symbols with no wire** | A symbol none of whose terminals has a wire, such as a breaker drawn over a wire without joining it. Folio reports are never listed. |
| **Branches between strip terminals** | A junction where a wire running from one strip terminal to another is split off to a third place. That cannot be built: the branch has to be made on a terminal. |
| **Device types** | Parts of a device type not drawn, symbols beyond the type, contacts linked to no master. See [Device types](device_types). |
| **Wires per terminal** | Terminals over the limit set in Project properties. See [Wires per terminal](wires_per_terminal). |
| **Terminal names** | Symbols with two terminals of one name. The symbol editor warns about that only when the symbol is saved. |
| **Wires in two cables** | One wire set as a core of more than one cable. |
| **Symbols with no part number** | Symbols the parts list holds that have an empty manufacturer reference. Folio reports, junctions drawn as terminals and symbols left out of the parts list are not listed. Each strip terminal is checked on its own. |
| **Unanswered prompts** | A label or text that still holds a `?` or `?name` a macro asked for. Looked for in symbol information, texts typed into a symbol, wire texts and free texts. |
| **Wire clearances** | Parallel wires closer than 1 M, or 2 M with a text between them. On by default only in a project drawn to scale. See [Drawing to scale](drawing_to_scale#8-the-two-new-checks). |
| **Texts on wires** | A wire text or free text that crosses a wire other than its own. On by default only in a project drawn to scale. See [Drawing to scale](drawing_to_scale#8-the-two-new-checks). |

**Designation side** (IEC 61082-1, 7.1.6.1): a symbol whose designation stands to its right on a vertical line, or below it on a horizontal one. Off in every project until switched on (section 7). See [Symbol texts](symbol_texts#1a-the-designation-left-of-or-above-the-symbol-iec-61082-1-7161).

**PLC channels** (IEC 61082-1, 7.4.7): an entry of a PLC card's I/O table with no channel symbol linked to it, and a PLC channel symbol linked to no card. Off in every project until switched on (section 7). See [PLC modules](plc_modules#8-checking-for-loose-ends).

**Potentials with several wire numbers**: one potential whose wires carry different numbers, such as 101 and 102. Either two signals were joined by mistake, or a number was changed on some of the wires only. It is the opposite of *Duplicate signal*, which finds one number on two potentials. Off in every project until switched on (section 7).

* The finding has a place for each number on each folio, the number on the fewest wires first: that is most likely the wrong one. Double-click a place to go to the wire.
* Wires are followed through terminals and folio reports, as in the duplicate check. A terminal set to separate potentials ends the potential. Bridges of a terminal strip count only when the project says **Bridges join the circuit** (see [Terminal strips](terminal_strips#bridges-join-the-circuit)).
* Not listed: wires with no number, and a formula such as `%F-1` that gives each folio its own text.

Added in [#2281](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2281).

![The Check panel with Potentials with several wire numbers switched on: one potential with the numbers 101 and 102, and wire 102 selected on the folio after a double-click](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/checks-several-numbers.png)

**Cable core colors** (IEC 60445): a PE wire on a core that is not green-yellow, or a green-yellow core on a wire known to be something else. Off in every project until switched on (section 7). See [Conductors](conductors#cores-by-colour-the-core-table-and-spares). Added in [#2229](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2229).

**Clamping points of terminal blocks**: the numbers in the **Clamping points** field of terminal symbols, for a block [drawn on several folios](terminal_strips#one-terminal-block-drawn-on-several-folios) or a single symbol with that field filled in. Off in every project until switched on (section 7, or right-click it in the Check panel). It lists:

| Finding | Meaning |
|---|---|
| *X2:3: clamping point 1 is wired in 2 places* | two connection points with a wire say they are the same clamping point |
| *X2:3: clamping point 5 is used, the block has 4 (...)* | the block's form has fewer points. Only the feed-through forms with 2, 3 and 4 connections say how many there are; other forms are not checked for this |
| *X2:3: its joined symbols differ (...)* | the symbols of one block have another type, function or form. One left at its default is not counted as different |

![The Check panel: Clamping points of terminal blocks (3), with -X2:3 clamping point 2 wired in 2 places, and clamping points 5 and 6 used on a block that has 4](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/checks-clamping-points.png)

* A symbol with an empty **Clamping points** field has its points counted from 1. A block drawn by several wired symbols is therefore listed until the field is filled in.
* Terminals that are in no terminal strip are checked too, each by itself.

Added in [#2298](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2298).

**Branches between strip terminals.** The check follows the wire through junctions and linked folio arrows and stops at every other terminal, so wires that meet on a terminal are not flagged. A junction whose symbol sets its chain order, with one wire on each connection, is not flagged. A terminal is named by its label, or `X1:7` when it has none.

The panel's **Options** menu has three choices for **Symbols with no wire**:

| Option | Default |
|---|---|
| **Leave out folios with no wire** (panel layouts, terminal plans) | on |
| **Leave out strip terminals** | on |
| **Leave out auxiliary contacts** | off |

The old check windows keep working and are unchanged.

Nine more checks are listed in [section 8](#8-nine-more-checks-and-their-fixes), with the fixes the panel can make.

Added in #1967, #1991, #2011.

---

## 5. Open wire ends

**Project → Check open wire ends...** opens **Check open wire ends**. A wire always joins two terminals, so it cannot be loose. The check finds three ways a wire can still stop:

| Problem | Meaning |
|---|---|
| **Folio report linked to no other report** | A folio report with a wire and no partner. |
| **Junction with one wire** | A junction with a wire on one side only. |
| **Wires that reach only one symbol terminal** / **Wires that reach no symbol terminal** | Connected wires that, once folio reports and junctions are followed, touch one terminal or none. |

The columns are **Problem**, **Folio**, **Position**, **Symbol** and **Wires**. Click a row to open that folio and select the wires and the symbol. **Refresh** reads the project again. The dialog says *Every wire leads somewhere.* when the project is clean.

A wire ending on a strip terminal with nothing on its other side is not reported.

Added in #1963.

---

## 6. Potential types

A project can give wires a *type* (for example 24V or PE) that sets how they are drawn. In the project's **Potential types** page, the mode chooses how the types apply:

| Mode | Meaning |
|---|---|
| **Draw conductors from their own style** | Types are off. This is the default. |
| **Draw conductors from their potential type, chosen on each conductor** | Each wire has its type. |
| **Draw conductors from their potential type, set on the source terminal** | Reserved; it does nothing yet. |

**Project → Check potential types...** lists every potential whose wires have different types, for example a neutral wired onto a protective earth. Click a row to select its wires on their sheet. It says *Potential types are off for this project, so there is nothing to check.* when the mode is off.

Types that are joined on purpose, such as 0V and PE at a power supply, can be declared on the Potential types page: pick two types and press **Join**. A potential that holds only joined types is not listed. Pairs are project-wide and are saved in the project.

The same result can be read with a query: `SELECT * FROM potential_mismatch`, on a `.qet`, `.qetz` or `.qetdb` project.

Added in #1768, #1770.

---

## 7. Check settings of a project

By default the options of the Check panel and of *Find duplicate signals and components* belong to the application, so two computers can give different results for one project. **Project properties → General → Checks** lets the project keep its own.

* **Use the application settings** is ticked by default and stores nothing. Untick it to give the project its own value for six switches: the three duplicate options (case-sensitive comparison, one designation is one device, a wire number is unique within its plant) and the three **Symbols with no wire** options of section 4. The Options menu and the duplicates window then change the project's value.
* A box for each check says whether the Check panel runs it on this project. The same is in the panel: right-click a check and choose **Switch this check off for this project** (or **on**).
* Right-click a finding and choose **Accept this finding...**. You are asked *Why it is right as it is (kept in the project):*. An accepted finding is neither listed nor counted, also after the project is reopened. **Options → Show accepted findings** lists them greyed with their note; **List this finding again** undoes it.

An accepted finding is known by its check and the symbols and wires it is about, not by position. It stays hidden while it concerns the same symbols and wires, even if its numbers change. Everything is saved in the project's properties, in `.qet`, `.qetz` and `.qetdb`, and only when used.

Added in #2008.

---

## 8. Nine more checks and their fixes

The Check panel also runs these nine checks (#2081). Three of them are off in every project until you switch them on (as **Designation side** and **PLC channels** are). Switch a check on in **Project properties → General → Checks**, where each check has a box under *Checks the Check panel runs on this project:*, or right-click the check in the panel and choose **Switch this check on for this project**. A check that is switched off is listed as *`<check>`: switched off for this project*.

| Check | On by default | Looks for |
|---|---|---|
| **Contacts without their device** | yes | A contact (a slave symbol) linked to no coil or main function, so its cross-reference is empty. Contacts that **Device types** already lists and PLC channels are left out. |
| **Devices without a label** | yes | A coil, protective device, PLC card or other main function with no label: no contact can point to it and no list can name it. |
| **PLC channels without an address** | yes | A PLC channel linked to a card but to none of its channels, a channel whose row on the card has no address, and a row of a card that a cross-reference uses but that has no address. |
| **Terminals in no terminal strip** | yes | Strip terminals that belong to no terminal strip, one finding per strip label (`X1`), because the terminal strip editor and its lists leave them out. |
| **Cables without a target** | yes | A cable with no label, a cable none of whose cores is on a wire, a core on a wire that no longer exists, and a core that ends at a symbol with no label (a cable list could not say where it goes). |
| **Unconnected terminals** | **off** | A terminal left free on a symbol that has wires, and a strip terminal wired on one side only. A spare contact is often free on purpose, which is why it is off by default. A symbol with no wire at all is **Symbols with no wire**'s finding, and folio reports and junctions are **Open wire ends**'. |
| **Interlocks and self-holding** | yes | The control circuit read as a graph. Two contactors whose main contacts would short-circuit the supply if both pull in must each have a normally closed contact of the other in their coil circuit (IEC 60204-1, 9.3.4); it reports pairs that can pull in together, pairs interlocked in one direction only and pairs kept apart only by push-buttons. Also a contactor that holds itself through its own contact with nothing to switch it off, and a loop of coils with no stable state. |
| **Wires too thin for their protection** | **off** | A wire behind a protective device whose rated current In is above the current-carrying capacity Iz of the wire (IEC 60364-4-43, 433.1). Iz is taken for PVC insulated copper, single cores in a duct (method B1), three loaded conductors, 40 °C. In is the device's current rating, else read from its designation (`C16`, `10 A`). |
| **Residual current devices** | **off** | RCDs in series that are not selective (the one in front must be of type S, with at least three times the rated residual current of the other), and socket-outlets with no RCD of at most 30 mA in front (IEC 60364-4-41, 411.3.3), read from the names and texts of the symbols. |

The unticked-by-default ones are off because the answer depends on things the drawing does not say: another installation method gives another Iz, and a machine or an installation for skilled persons may need no RCD.

![The Check panel on the industrial example: the new checks listed with Contacts without their device, PLC channels without an address and Cables without a target showing nothing found, Devices without a label (1) and Terminals in no terminal strip (11) open with their findings, and Unconnected terminals, Wires too thin for their protection and Residual current devices shown as switched off for this project](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/checks-new-checks.png)

**What a check cannot decide.** When a check could not look at something, the panel says so instead of showing a clean result. The text goes after the check's name (*`<check>`: `<note>`*), and as a tooltip when there are findings too:

* **Interlocks and self-holding** (a check that left something out reads *nothing found, not everything checked*, and the rows below say what): *The project has no coil with two terminals.*, *No coil of the project has a contact.*, *The supply of the control circuit was not found (no wire with the function L+ and M, and no protective device in front): n coil(s) not checked.*, *Never supplied from the rails found, interlock not checked: ...*, and *Circuit too large to follow, not checked: ...*. The supply is found from wires whose function names it (`L+`, `M`, `N`...) or from the protective devices in front.
* **Wires too thin for their protection**: *n protective device(s) with no current rating, not checked.*; *n protective device(s) whose supply side was not found (no source symbol and no open supply wire), not checked.* (add a source symbol at the infeed); *n wire(s) with no cross-section between 1.5 and 120 mm², not checked.* Main switches and switch-disconnectors protect nothing and are skipped.
* **Residual current devices**: cases left undecided, such as an RCD with no rated residual current in its texts, an RCD whose supply side was not found, and a socket-outlet whose supply was not followed back to a protective device.

### Fixes

Some findings can be put right from the panel. Right-click the finding and the first entry of the menu is **Fix: ...**, naming what it will do; the finding is shown in **bold** and its tooltip ends with *Fix: ...*. The fix is one step on the project's undo stack, the checks run again, and the panel's summary starts with *Done: ...*. A project that is read-only has no fixes. Only three kinds of finding have one, and only when the right answer is the only one:

| Finding | The fix |
|---|---|
| **Devices without a label**, when the symbol follows an element numbering | **Fix: Give it the label -K3** (or *Give it number 3 of `<numbering>`*): the first free number of that numbering, as it would be numbered automatically. |
| **Contacts without their device**, when exactly one device carries the contact's label | **Fix: Link it to -K1 on folio 3**: links the contact to that device. Not offered for PLC channels, or when the label belongs to two devices or none. |
| A folio report linked to no other report (**Open wire ends**), when exactly one free report of the other direction on another folio has the same key, the report's label or else the function of its wire | **Fix: Link it to the report `<key>` on folio 4**. |

Findings of every other check have no fix: they are for you to decide. As with any finding, **Accept this finding...** keeps it out of the list (section 7).

![The Check panel with Contacts without their device opened: two findings in bold, and the right-click menu of one of them showing Fix: Link it to desc on folio 5/12, Accept this finding... and Switch this check off for this project](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/checks-fix-menu.png)

---

## 9. Checking while you draw

*Settings → Configure QElectroTech → General → Projects*, group **Folios and macros**: **Check the project while drawing**. It is off by default.

With it on, a button such as **1 new finding(s)** appears in the status bar a moment (about 1.5 seconds) after an edit that brought in a mistake. Click it for the list, and click a finding to go to its place. A finding with several places, such as two symbols called `-K1`, opens a list of them.

![The status bar button 1 new finding(s) opened after a second relay was called K1: Duplicate component -K1 with its two places, Do not report these again and Check project](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/checks-while-drawing.png)

It runs five of the checks of section 4:

| Check | Tells you |
|---|---|
| **Duplicate signals and components** | a label or wire number is now used twice |
| **Potential types** | wires of two types were joined |
| **Wires per terminal** | a terminal now has too many wires |
| **Wires in two cables** | a wire became a core of a second cable |
| **Cable core colors** | a core does not match its wire, when that check is switched on |

* **Only what is new.** Faults the project had when it was opened are not repeated; the Check panel lists them all.
* A finding goes away when you put it right. **Do not report these again** takes the ones listed now as known.
* **Unfinished work is left alone.** Open wire ends and symbols with no wire are normal while you draw, so they stay in the Check panel.
* A check that is switched off for the project (section 7) is not run here either.
* With the setting on, every folio is read when the project is opened. On a large project this takes a moment, and a progress bar shows it.

Added in [#2268](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2268).

---

## See also

* [Navigating folios](navigating_folios)
* [Title blocks](title_blocks)
* [Languages of QElectroTech](languages)
* [Search and replace](search_and_replace)
* [Reports and lists](reports_and_lists)
* [Device types](device_types)
* [Wires per terminal](wires_per_terminal)
* [Conductors](conductors)

> Checked against build `5e424a6f0` on 2026-12-25 (upstream master; *Clamping points of terminal blocks*, by hand: switched on from the panel, the first two findings. The third by ctest `tst_terminaljoin`). Nothing else re-checked.
> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; by hand: **Check the project while drawing** on, a relay renamed to a label in use, and the button **1 new finding(s)**. The list it opens and **Potentials with several wire numbers**: tried by hand on builds of #2268 and #2281 before they were merged, which is where the pictures come from. **Cable core colors** read from source).
> Earlier: checked against upstream master `988c8cfe0` (build-fast of that tree) on 2026-12-17: section 8 by hand: **Project → Check project** on `examples/industrial.qet` and on a copy of `affuteuse_250h.qet` with two contacts unlinked (the nine check names, *switched off for this project*, *nothing found, not everything checked*, the bold findings, **Fix: Link it to desc on folio 5/12** in the right-click menu, and the *Done: ...* line after choosing it); which checks are off by default and what each looks for read from `projectcheck.cpp` and `circuitcheck.cpp`; the other two fixes (device label from a numbering, folio report) read from `checkfixes.cpp`, not run; the check boxes in Project properties read from source.
> Checked against build `98d04e2a9` on 2026-12-14 (upstream master, build-fast of that tree; section 2: the label **Cell numbering starts from:** read from source and seen in Project properties on that build; the stale cells fix read from source). Earlier: checked against build `b49ce16c4` on 2026-11-27 (by hand: the screenshots and menu paths in the sections added on 2026-11-27 were taken on that build; the other details of those sections read from source).
> Checked against build `735bd2aef` on 2026-12-09 (the PLC channels paragraph: switched on and run with Check project on that build). Earlier: checked against build `9daebfce4` on 2026-12-08 (the Designation side paragraph: switched on in Project properties and run with Check project on that build).
> Checked against build `3a06a1c6d` on 2026-12-01 (the two drawing-scale checks, read from the source; the rest as checked before).

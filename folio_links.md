# Linking wires across pages

A wire that runs off the edge of one page and continues on another is drawn in
QElectroTech as a pair of **sheet reports** — one arrow saying "continues on
page 4", another on page 4 saying "comes from page 2", and a link between them.

> **Vocabulary.** This page says *page* and *wire*; the interface says
> **sheet** and **conductor** (earlier versions and many forum posts
> say *folio*). A sheet report is also called a *folio report*, or a
> *renvoi de folio* in French. They are the same things —
> see the **[glossary](#7-vocabulary)** at the end.

Source: `sources/qetgraphicsitem/reportelement.cpp`,
`sources/undocommand/linkelementcommand.cpp`, `sources/pdf_links.cpp`.

---

## 1. The two halves

A sheet report is an ordinary element whose `link_type` is one of two values:

| `link_type` | Editor label | Meaning |
|---|---|---|
| `next_report` | Next sheet reference | the wire continues **onward** from here |
| `previous_report` | Previous sheet reference | the wire **arrives** here from elsewhere |

You place them like any other element, from the terminals and reports section of
the collection, and connect a wire to each. At that point they are two unrelated
arrows: **placing them does not link them.** The link is a separate, explicit
step.

---

## 2. Making the link

Select a report element and open its properties. It offers *Link the element*,
with a list of the **free** reports of the opposite kind elsewhere in the
project — free meaning "not already linked to something". The list shows each
candidate's wire number, function, tension/protocol, position and sheet title,
so you can tell two similar arrows apart.

Pick one, and the pair is linked. The operation is undoable.

To relink, unlink first: a report holds exactly one link, and linking it to a
new partner replaces the old one — the previous partner is silently freed.

---

## 3. What QET checks, and what it does not

This is worth knowing precisely, because it is less than most people assume.
When deciding whether two elements may be linked, QET checks **two things**:

1. **Type** — a `next_report` may only link to a `previous_report`, and vice
   versa.
2. **Freedom** — both must currently be unlinked (or already linked to each
   other).

That is the whole contract. QET does **not** check:

- that the two reports are on **different pages** — you can link two reports on
  the same sheet;
- that either one has a **wire connected** at all;
- that the wires at the two ends belong to the same **potential**, or carry the
  same number, or are electrically related in any way;
- that the arrows **point** in sensible directions.

A sheet report link is therefore a statement *you* make about your drawing, and
QET renders it faithfully without verifying it. Two arrows can claim continuity
between wires that have nothing to do with each other, and nothing will object.

If you want that checked, check it yourself — see §6.

---

## 4. What the label shows

The text on a report is not about itself. It describes **the other end**: where
the wire goes, or where it came from.

The format comes from one project-wide setting, *Project properties →
cross-references*, stored as:

```xml
<report label="%f-%l%c"/>
```

With the default `%f-%l%c`, a report whose partner sits on page 4 at row B,
column 7 reads `4-B7`. Change that one setting and every report in the project
changes with it. The variables are the ordinary label variables — see
**[Variables & formulas](variables)**.

Typing a report's label such as `4-B7` into **Ctrl+G** jumps
to that page and zooms onto the cell — see
**[Finding your place on a sheet](navigating_folios)**.

Because the text is generated from the partner's position, it **follows the
partner**. Move the other arrow to a different column, insert a page ahead of
it, and the label updates by itself.

### Only five variables work inside a report's text

A report's dynamic text is restricted to a small set — much smaller than an
ordinary element's. The table lists the five that existed first; `%{conductor_type}`
and `%{remote_endpoint}` (§10) are offered too:

| Variable | Shows |
|---|---|
| `%{label}` | the wire number |
| `%{function}` | conductor function |
| `%{tension_protocol}` | tension / protocol |
| `%{conductor_color}` | wire colour |
| `%{conductor_section}` | wire section |

Anything else you put in a report's composite text is stripped. If you expected
`%{comment}` or a manufacturer field to appear on a sheet report, this is why it
does not.

---

## 5. Wire numbers and the link

Two behaviours follow from a report being a page-crossing marker rather than a
real piece of hardware:

- **A report terminal is not counted as a connection.** When QET builds the list
  of wire numbers, terminals belonging to a report element are deliberately
  skipped, because they do not represent a real terminal on real equipment. A
  wire that runs between two pages is not reported as having two extra ends.
- **Numbering does not cross the link automatically.** The two wires are
  separate conductors on separate pages, each in its own potential. Giving both
  ends the same wire number is a matter of numbering them consistently — see
  **[Auto-numbering](autonumbering)** for how a new conductor takes or inherits
  a number.

---

## 6. Checking and exporting links

**In an exported PDF the links become clickable.** A report's label is turned
into a hyperlink that jumps to its partner on the other page — so a reader can
follow a wire through a set of drawings with the mouse. The arrow itself of a
linked report is a link only if **Make the folio report arrows links** is
ticked in *Export to PDF* (or `--link-report-arrows` is given), see
[Printing and exporting](printing_and_export#making-the-folio-report-arrows-links).

There is a condition: the link is only injected when the text **actually shows
the label**, i.e. it is the element-info text `label`, or a composite text
containing `%{label}`. A report whose text you replaced with something else is
still linked, but is not clickable in the PDF.

**To audit every link in a project**, use the CLI:

```bash
qelectrotech --export-links myproject.qet links.csv
```

That lists each linkable element and what it links to, **flagging masters and
slaves and reports that have no link**. Since QET will not tell you about a
forgotten arrow while you draw, this is the practical way to find one — a report
with no partner is a wire that goes nowhere.

---

## 7. Vocabulary

| This page says | The code says | The interface says |
|---|---|---|
| page | diagram | sheet |
| wire | conductor | conductor |
| link between pages | sheet report | sheet reference |
| onward arrow | `next_report` | next sheet reference |
| return arrow | `previous_report` | previous sheet reference |
| cross-reference | master / slave | cross-reference |

---

## 8. Sheet reports are not cross-references

The two mechanisms look alike and are often confused:

| | Sheet report | Cross-reference |
|---|---|---|
| Links | a wire to its continuation | a coil to its contacts |
| Types | `next_report` ↔ `previous_report` | `master` ↔ `slave` |
| How many | exactly **one** partner each | one master, **many** slaves |
| Text shows | the other end's position | the list of contacts, or the coil's position |

Cross-references are covered in **[Linking elements](element_linking)**.

One rule they share, and one they do not: both require matching types and a free
partner, but a master/slave pair has an extra restriction — a **PLC** master
links only to a **PLC** slave, and a non-PLC master only to a non-PLC slave.

---

## 9. Things that catch people out

- **Placing two arrows does not link them.** The link is an explicit action; a
  drawing can look finished and contain no links at all.
- **Nothing validates the link.** Same page, no wire, unrelated potentials — all
  permitted. `--export-links` is the check.
- **Linking replaces, it does not add.** A report has one partner; pointing it at
  a new one frees the old silently.
- **Most variables do not work in a report's text** — only the five in §4.
- **The label describes the partner, not itself.** If a label looks wrong, the
  thing to move is usually the arrow at the *other* end.
- **A report whose text does not show `%{label}` is not clickable in PDF**, even
  though the link exists.

## 10. Added 15 – 26 November 2026

### What chains folio reports together

With chaining on (see **[Wiring tools](wiring_tools#3-chained-folio-reports)**), a
report used to be chained to another by the **label** it carries, so every report
symbol had to be given one by hand. A project can now chain by the **function of
the wire** its terminal holds instead: the same wire the report already reads its
texts from. A drawing usually labels its wires anyway, so the reports chain with
nothing typed on the symbol. A report without a label, or without a wire of its
own, is never chained.

Where to set it, beside the tick box that turns chaining on:

| Where | Setting |
|---|---|
| *Project properties* | group **Chain folio report elements by**: **Their label** or **The function of their conductor** |
| *Settings → Configure QElectroTech → General*, tab **Projects** | the same group, for projects created from now on |

The group is greyed out until **Enable chained folio reports for report elements** is ticked.

![Settings → Configure QElectroTech, General, tab Projects: the chained folio reports tick box and the group Chain folio report elements by, set to The function of their conductor](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/folio-links-chain-key.png)

Changing the choice dissolves the chains of the project and makes them again from
the new key; it is one undo step (**Change what chains folio report elements
together**). Only a project that chains by the wire function writes
`key="function"`, so a file saved before this is read and saved as it always was.
The label is the default.

Three things keep chains right as wire names are edited:

- Changing the function of a wire, or taking the wire away, makes the links of
  that name again, as a changed label already did.
- A name written over a potential (**apply to all conductors of this potential**)
  no longer makes a report jump to the wires of another folio.
- A report that takes the name of a chain and sits between two of its reports
  makes the chain go around it, in the order of the folios.

Added in #1948.

### Remote endpoint: the device and terminal at the far end

A report's dynamic text can show the **device and terminal reached across one or
more folio links**, filled in by QElectroTech. The information is called **Remote
endpoint** in the element editor's list of dynamic text fields (text from
*Element information*; the list offers it when the symbol's type is a folio report or a conductor definition mark), and `%{remote_endpoint}` in a composite text. It is
one of the variables a report's text can use, beside the five of §4.

The result reads like `K1:A1`: the device's label, a colon and the terminal's
name. A slave symbol with no label of its own takes its master's label. It
updates when the wiring or the device name changes, and it follows links even
through folios that are not open.

It is left blank, so that you can use a manual text instead, when:

- the branches reach different devices or different pins,
- a connection is missing on the way, or
- the links run in a loop.

Where several branches reach the same device and pin, the answer is that one.
Existing arrows keep their text source. Added in #1864.

### Reference destination: a free text that jumps to a sheet

A free text such as `/2.1` tells the reader where to look, but nothing took them
there. Select the free texts and use **Edit > Texts > Reference destination...**. A dialog,
**Reference destination**, asks for a **Folio** (listed as number and title). One
undo step covers all selected texts. **Remove the link** clears it.

- **Ctrl-click** on such a text shows that folio.
- A **PDF export** turns the text into a link to that folio's page.
- It is navigation only: **there is no electrical link**.

The folio is saved as an optional `destination` attribute of the text, written only
when set, so other projects save as before. It is also in the project database
(`drawing_item` rows). Added in #1702.

### Deleting a folio and its links

Deleting a folio takes its symbols with it, but a master or slave somewhere else
that was linked to one of them used to keep the link in memory. The master went on
counting the contact, stayed full and would not take a new one; the slave stayed
linked, so it could not be linked again; and the PLC table drew the contact,
naming a folio the project no longer held. Only closing and reopening cleared it.
A link is now not counted, listed or drawn while its folio is away. **Undo**
brings the folio back with the link as it was. Nothing is unlinked, and files open
unchanged. Added in #1931.


## 11. Star folio reports and pair cross-references

Two more kinds of cross-reference, both chosen per symbol. A symbol that is
neither keeps working exactly as before, and a project that uses neither saves as
before: the two are written as attributes only when set.

### A star folio report

A folio report is linked to one report of the other kind. A supply such as `+24V`
that goes out to many sheets needs more: make the report a **star**.

1. Select the folio report (the going or the coming arrow) and open **Selection
   properties → Sheet reference**.
2. Tick **Star: link every report of this name on the other folios** under the
   list.

![A star going arrow on sheet 1 after the box is ticked: its text reads 2-B2 3-B2, the Star box is ticked and the panel says This element is already linked](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/folio-links-star-report.png)

One undo step (*Star folio report*) ticks the box and links the star to every report
that fits: a **free** report of the **other kind**, on **another sheet**, with the
**same name**. The name is the report's label; failing that, the function of the
wire on its terminal; failing that, that wire's number. The star's own text names
every report it is linked to (`2-B2 3-B2`), in sheet order, each as the project's
report formula writes it. Each partner shows the star's position as before
(`1-B5`).

![Sheet 2: the coming arrow linked to the star shows 1-B5, the position of the star on sheet 1](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/folio-links-star-partner.png)

- While the star is ticked its list stays open, so a report added later can be
  linked by hand.
- A report that is itself a star is never found as a partner, and the reports a
  star finds are always on other sheets than its own.
- With chaining on (see above), a star takes the free reports of its key first.
- Clearing the box (*Folio report with one partner*) keeps the first link and lets
  go of the others; undo takes them all back.
- A sheet that is not built yet is built only when its report rows could carry
  that name, so ticking the box does not open every sheet of a large project.
- Saved as `reportStar="true"` on the report, written only when set.

#### All wires of a star are one potential

> **Status: pending.** This section describes
> [PR #2276](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2276),
> not yet merged. Nothing here works until that lands: check the PR before
> trying it in your own build.

Until now only the first link of a star was followed: change a wire of the star
from 24V to 48V with **Apply properties to all conductors of this potential**
ticked, and only the first sheet followed. With this change:

- the change reaches every sheet, whichever wire of the star you start from;
- the duplicate check no longer reports one number on two branches of a star;
- the dialog that asks which number to keep also appears when only a later branch
  has another number, and all links are kept.

Wires that already differ are not changed when the project is opened.

### A pair cross-reference

A contact wired on one sheet can be drawn once more on another, **as a drawing
only**: a second symbol of the same contact, joined to the same coil with the
same contact group. It is a *pair cross-reference*, as in EPLAN.

1. Select a linked contact (not a PLC slave) and open **Selection properties →
   Cross-reference (slave)**.
2. Press **Show as pair cross-reference...** and choose the sheet in **Folio to
   show the contact on:** (listed as `number - title`, the contact's own sheet
   first).

The copy appears at the same place on that sheet, or beside the contact when you
choose its own sheet, selected, in one undo step (*Pair cross-reference of K1*).
The button reports why it cannot: *Link the contact to its coil or main function
first*, *The project is read-only*, or *The symbol of the contact cannot be built*.

What makes it a drawing only:

- The coil's contact mirror, its counts and the lists do not see the copy; the
  coil keeps the contacts it had.
- The copy follows the label and terminal names of its contact. It takes no wire
  (its terminals cannot be joined), and a copy pasted on its own comes in as an
  ordinary contact.
- The two point at each other. The copy's cross-reference shows where its contact
  is, and the contact's adds where its copies are, after a space. Both follow the
  project's slave label, including the IEC `/.B2` form (see
  [Revisions, document kinds and drawing standard](revisions_and_documents)).
- On the copy the same button reads **Go to the real contact (this is its pair
  cross-reference)** and shows it. Its **Unlink** button is hidden: delete the
  copy instead.
- If its contact is deleted, the copy's text shows `(?)` and the button reads
  **Make it an ordinary contact (its real contact is gone)**: one undo step that
  turns it into a plain contact to link again.
- Saved as `pairOf` (the uuid of the real contact) on the copy, written only when
  set. A copy keeps its contact group and terminal names through save and reopen.

Added in #2080.

---

See also: **[Linking elements](element_linking)** ·
**[Wiring tools](wiring_tools)** — chained folio reports ·
**[Conductors](conductors)** — potentials and wire numbers ·
**[Variables & formulas](variables)** ·
**[Auto-numbering](autonumbering)** ·
**[Automating QElectroTech](api_reference)**

> Checked against build `b5a15bfcc` on 2026-12-25 (upstream master; the text on the wires of a star is about an open pull request: ctest on that branch). Nothing else on the page re-checked.
> Earlier: checked against build `98d04e2a9` on 2026-12-14 (upstream master, build-fast of that tree; section 11: by hand on a demo project of three sheets, the Star box ticked and both texts read; the pair cross-reference button, its dialog and messages read from source, not run). Earlier: checked against build `b49ce16c4` on 2026-11-27 (by hand: the screenshots and menu paths in the sections added on 2026-11-27 were taken on that build; the other details of those sections read from source).

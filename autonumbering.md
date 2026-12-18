# Auto-numbering

QElectroTech can number elements, conductors and sheets for you. There are
**three independent numbering systems**, plus terminal numbering, which is a
fourth thing entirely and works differently.

| System | Numbers | Set in |
|---|---|---|
| Element | element labels (`K1`, `Q55`) | Project properties → element auto-numbering |
| Conductor | conductor texts (wire numbers) | Project properties → conductor auto-numbering |
| Sheet | the sheet field's `%autonum` | Project properties → sheet auto-numbering |
| Terminal | terminal strip numbering | its own dialog — see §8 |

Each project can hold **several named schemes** per system, and each sheet
chooses which scheme it uses. That is how one project can number power wiring
one way and control wiring another.

Source: `sources/autoNum/` — `numerotationcontext.cpp`,
`numerotationcontextcommands.cpp`, `assignvariables.cpp`, and `ui/` for the
editors; `sources/conductorautonumerotation.cpp` for conductors.

A project can also number its wires by a plain pattern such as `{page}.{n:2}`,
without schemes: **Project → Wire numbers by pattern...**, described in
[Conductors](conductors#19-wire-numbers-by-a-pattern).

---

## 1. A scheme is an ordered list of parts

A numbering scheme (a *numerotation context* in the code) is a list of **parts**
joined together in order. `K` + a unit counter gives `K1`, `K2`, `K3`. Sheet
number + `-` + a counter gives `3-1`, `3-2`.

Each part has a type, and sixteen types exist:

### Counter parts

These hold a number and advance. Seven types:

| Type | Padding | Notes |
|---|---|---|
| `unit` | none | plain counter: 1, 2, 3 |
| `ten` | to 2 digits | 01, 02 … 10, 11 |
| `hundred` | to 3 digits | 001, 002 … 010 … 100 |
| `unitfolio` | none | as `unit`, but restarts on each sheet |
| `tenfolio` | to 2 digits | as `ten`, per sheet |
| `hundredfolio` | to 3 digits | as `hundred`, per sheet |
| `wrap` | none | wraps back to 0 every *modulus* values |

The `folio` variants are the useful ones for drawings where numbering should
restart per page rather than run through the whole project.

### Context parts

These take their value from where the element is, not from a counter:

| Type | Becomes |
|---|---|
| `idfolio` | the sheet index (`%id`) |
| `folio` | the sheet field (`%F`) |
| `plant` | the sheet's installation (`%M`) |
| `locmach` | the sheet's location/machine (`%LM`) |
| `elementline` | the element's row letter (`%l`) |
| `elementcolumn` | the element's column number (`%c`) |
| `elementprefix` | the element's prefix |

### Text parts

| Type | Becomes |
|---|---|
| `string` | fixed text you type — the `K` in `K1` |
| `alpha` | a letter that advances a, b … z, aa, ab … |

`alpha` increments like a spreadsheet column name: base-26, carrying
right-to-left on `z`, and prepending a new leading letter when the whole string
overflows. It preserves the case of each position, so a scheme starting at `A`
runs `A`, `B` … `Z`, `aA` — the prepended letter is always lowercase.

---

## 2. What each part can be told

Beyond its type, a counter part carries four settings:

| Setting | Meaning |
|---|---|
| **Value** | the current value — what the next thing numbered will get |
| **Increase** | the step, normally 1 |
| **Initial value** | what the part resets to |
| **Modulus** | for `wrap` only: wrap back to 0 every N values |
| **Format** | zero-padding mask, spreadsheet style: `00` pads to two digits, `000` to three |

**Format overrides the type's natural padding.** `ten` pads to two digits on its
own; giving it a format of `0000` makes it four. An empty format keeps the
type's own width, which is also what every scheme written before the format
field existed does — so old projects are unaffected.

---

## 3. From a scheme to a label

A scheme does not produce the label by itself. It supplies **sequences**, and a
**formula** decides where they go.

The formula is ordinary label text with `%sequ_1`, `%seqt_1`, `%seqhf_2` and
friends in it — see **[Variables & formulas](variables)** for the full list.
The `_1`, `_2` suffix picks which of the scheme's parts of that family to use,
in the order they are defined.

So a scheme with one `string` part (`K`) and one `unit` part, with formula
`K%sequ_1`, produces `K1`, `K2`, `K3`. Changing the formula to
`%f-K%sequ_1` produces `3-K1` on sheet 3, without touching the scheme.

A sequence variable whose index the scheme does not define is **left in the text
verbatim**. A label reading `%sequ_2` means the scheme has only one unit part —
it is not a numbering failure, and nothing warns you.

### Choosing variables: the fx button

A formula field that takes the short `%` variables ends in a small **fx**
button (tooltip *Choose a variable, and see what the formula gives*). It opens
a window titled **Variables** that lists only the variables that work in that
field, so a formula can be built without the list above.

![the Variables window opened from the wire formula in Project properties, Auto Numbering, Conductors, with %prefix typed and flagged in red](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/formula-variable-picker.png)

| Part of the window | What it does |
|---|---|
| The list | grouped *Folio*, *Symbol*, *Wire* and *Counters*; the columns are **Name**, **Type** (the text typed, such as `%wc`; a counter shows `%sequ_N`) and **Gives, for example** |
| Hover or select a row | says in a sentence what the variable gives |
| **Insert**, or double-click a row | puts the variable into the field at the cursor. Greyed while no row is selected, and does nothing while the field is disabled |
| **Counter number in the numbering rule** | appears for a counter row (`%sequ_`, `%seqt_`...) and is the number that follows the name: 1 is the first part of that family in the scheme |
| **Formula** and **Gives, with example values** | the field's text and what it works out to with made-up values (a folio `=A1/3`, row B column 4, prefix `K`, wire colour `BU`, counter 7...). It follows the field while you type; the window stays open and you can keep editing the field |
| Red line | a variable typed in the field that does not work there: *%prefix does not work here: it works in a symbol's label, cross reference and folio report texts.* It appears in the window only, not on the field |

The window is not modal, and it closes with the field it belongs to.

Where the button is, and what its list holds:

| Field | Variables listed |
|---|---|
| Project properties → Auto Numbering → **Elements**, the formula | folio, symbol (`%c`, `%l`, `%prefix`) and counters |
| A symbol's **Label formula**, in the properties of one symbol and in the multiple-selection edit | the same |
| Project properties → Auto Numbering → **Conductors**, the formula; a wire's **Text Formula**; the formula of the replace-wires dialog | folio, wire (`%wf`, `%wv`, `%wc`, `%ws`, `%wt`, `%wb`) and counters |
| A sheet's **Sheet:** field, in the title block properties | only `%id`, `%total` and `%autonum` |

For the cross reference and folio report texts the window lists, besides the
folio variables, `%c`, `%l` and `%prefix`, but no field has the button yet.
The window and its labels are translatable like the rest of the interface.

---

## 4. When numbering runs

**Elements** are numbered when placed, if the sheet has an element scheme
selected and new elements are not frozen.

**Conductors** are more involved, because a wire number belongs to a *potential*
— every conductor electrically joined together — not to one conductor:

- Drawing a conductor onto an **existing potential** makes it inherit that
  potential's number rather than taking a new one.
- If the conductors already in that potential **disagree** — different texts or
  different formulas — QET cannot guess, and opens the **potential selector**
  so you choose which numbering the joined potential should take.
- Only a genuinely **new** potential draws a fresh number from the scheme.

That is why adding one wire sometimes renumbers nothing, and sometimes asks a
question.

> A related subtlety worth knowing: sheet variables in a conductor formula
> resolve **per conductor**, not per potential. A potential spanning two sheets
> therefore does not get one sheet number for the whole potential — each
> conductor resolves against the sheet it is drawn on.

---

## 5. Freezing

Freezing stops numbers changing when the drawing does. There are three levels,
and they are easy to confuse:

| Scope | What it does |
|---|---|
| **Project** — freeze new elements / new conductors | newly placed items are created with their label frozen |
| **Sheet** — `freezeNewElement`, `freezeNewConductor` | the same, per sheet |
| **Item** — freeze label | this one element or conductor keeps its current text |

A frozen label is no longer recomputed. Insert a sheet ahead of it, and a frozen
`3-K1` stays `3-K1` while its unfrozen neighbours become `4-K1`. That is the
point of the feature — an issued drawing should not renumber itself — but it is
also why a project can end up with numbers that disagree with their own formula.

---

## 6. Sheet auto-numbering

Sheet numbering is the odd one out: it feeds a single variable, `%autonum`,
which is only meaningful in the **sheet field**. Set the sheet field to
`%autonum` (instead of the default `%id/%total`) and the sheet scheme decides
what appears.

Note the consequence: `%f`, `%l`, `%c` and `%{…}` do **nothing** in the sheet
field — it understands only `%autonum`, `%id` and `%total`. See
**[Variables & formulas](variables)** §6. The **fx** button next to the field
(§3) lists just those three.

---

## 7. How it is stored

Schemes live in the project's default properties:

```xml
<conductors_autonums current_autonum="control" freeze_new_conductors="false"
                     auto_break_conductors="false">
    <conductor_autonum title="control" formula="%sequ_1">
        <part type="unit" value="1" increase="1"/>
    </conductor_autonum>
</conductors_autonums>
<folio_autonums>
    <folio_autonum title="pages"> ... </folio_autonum>
</folio_autonums>
<element_autonums current_autonum="default" freeze_new_elements="false">
    <element_autonum title="default" formula="%sequ_1"> ... </element_autonum>
</element_autonums>
```

Each `<part>` carries `type`, `value` and `increase`. Three more attributes are
written **only when they apply**: `initialvalue` for the three `…folio` counter
types, `modulus` for `wrap`, and `format` only when a padding mask was actually
set. An absent attribute therefore means "not applicable" or "default", not
zero.

`current_autonum` names the scheme in use. A scheme with an empty title or an
empty formula is **not written at all** — so a half-configured scheme silently
disappears on save.

Per sheet, `<diagram>` carries `freezeNewElement` and `freezeNewConductor`.

---

## 8. Terminal numbering is a different feature

Numbering the terminals of a terminal strip is **not** part of this system. It
has its own dialog, and it respects a per-element flag: an element whose
information carries `auto_num_locked = "true"` is skipped rather than
renumbered.

That flag is compared against the exact string `"true"` — see
**[Linking elements](element_linking)** §6. Terminal strips themselves are
covered in **[Terminal strips](terminal_strips)**.

### The Numbering menu

The **Numbering** menu holds the two numberings that run over a whole
project at once.

**Automatic numbering of terminals** opens a dialog of the same name. It numbers
the terminals of the project by their position on the sheets. Empty and locked
terminals are skipped, and the terminals must already carry labels of the form
`-X:AB`: the part before the colon names the terminal block and can be anything,
the part after it is replaced by the number.

| Control | Choices |
|---|---|
| **Priority of axes** | *Priority to the X-axis (horizontal)* or *Priority to the Y-axis (vertical)*: which way the terminals are counted |
| **Type of numbering** | *Numeric only (1, 2, 3...)* or *Alphanumeric (A, B, C... 1, 2...)*, with *Number the letters as well* |
| **Terminal blocks** | one tick per terminal block; untick the ones to leave alone |

The whole numbering is one undo step, *Automatic terminal numbering*.

**Cable numbering** shows the rule the project numbers its cables with, and
edits it: a rule changed here is the one the project keeps, and new cables are
numbered by it as they are drawn.

| Control | What it does |
|---|---|
| the rule | the same editor as the other numbering rules (§1), for the project's one cable rule |
| **Axis priority** | *Priority to the X axis (horizontal)* numbers the cables from left to right, *Priority to the Y axis (vertical)* from top to bottom |
| **Renumber all cables** | numbers every cable of the project again from the start of the rule, in that order, so a number left free by a deleted cable is filled. If some cables were named by hand, you are asked whether to renumber those too: **Yes**, **No** (the default: they keep their names) or **Cancel**. One undo step; the window closes when it is done |

An incomplete rule is refused with *The rule is not complete yet*. Cables
themselves are described on [Conductors](conductors).

---

## 9. Things that catch people out

- **An undefined sequence variable prints itself.** `%sequ_2` on a drawing means
  the scheme defines one unit part, not two.
- **A scheme with no title or no formula is dropped on save.** It will be gone
  when you reopen, with no message.
- **Freezing is remembered per item**, so a project can contain labels that no
  longer match their formula, on purpose.
- **A new conductor usually does not get a new number** — it inherits the
  potential's. If you expected a fresh number, check whether the wire is
  electrically joined to something already numbered.
- **Format overrides type padding**, so `ten` with format `0` produces
  unpadded numbers despite its name.

---

See also: **[Variables & formulas](variables)** ·
**[Linking elements](element_linking)** ·
**[Terminal strips](terminal_strips)** ·
[Project XML](project_XML)

> Checked against build `7e82f9b88` on 2026-12-19 (the fx button and the Variables window, §3: opened by hand on that build from Project properties → Auto Numbering → Conductors with `%prefix` typed in the formula, which gave the red line and `7-BU%prefix`; the picture was taken there. Which fields carry the button, the variables each lists, the labels and the Insert and counter rules: read from `formulavariables.cpp`, `formulavariablepicker.cpp` and the places that call `attach`; the other fields were not opened). Earlier: checked against build `98d04e2a9` on 2026-12-14 (upstream master, build-fast of that tree; the pointer to wire numbers by pattern near the top: read from source). Earlier: checked against build `7d5728e20` on 2026-12-05 (read from source: the Numbering menu section added that day, from `terminalnumberingdialog.ui`, `cablenumberingdialog.cpp` and `qetdiagrameditor.cpp`; not run). The rest of the page has no receipt.

# Importing a PDF printed by QElectroTech

A PDF that QElectroTech wrote can be turned back into an editable project:
every page becomes a folio of the size its frame shows, the elements are
placed where they were drawn (turned and mirrored as they were), and the wires
become conductors between the terminals they end on. It is for the day the
`.qet` is lost and only the PDF is left.

The import is a **command-line program**, `tools/pdf_import/pdf_to_qet.py`.
There is no menu entry. It follows
[discussion #2124](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/2124).

It does not guess at anything silently. Next to the project it writes
`<name>_open_questions.txt`: one line for everything the PDF does not say
unambiguously, with the folio, the position, what was found and what was
assumed.

If you control the PDF, there is a better route: export it with the project
attached (**Include the project file**, see
**[Printing and exporting](printing_and_export#the-project-file-inside-the-pdf)**).
The import then gives that project back exactly, with nothing recognised or
assumed.

---

## 1. What you need

| Need | Detail |
|---|---|
| Python | 3.10 or newer, no packages: the PDF is read with the standard library |
| QElectroTech with scripting | a build with the Qt Qml module (`QET_HAS_SCRIPTING`): the import has QElectroTech make the project through its [scripting](scripting) API |
| `QET_BINARY` | environment variable: the `qelectrotech` program to run |
| `QET_COMMON_ELEMENTS_DIR` | environment variable: the common elements collection the symbols are looked up in |

The index of the collections is built on the first run and kept. On the build
this page was checked against, building it for the common collection took
56.8 s for 9028 definitions; the README quotes about a minute and a half for
about 9000 definitions, and about a second to load it afterwards. It is built
again when a definition is added, removed or changed. It is kept in the user's
cache folder, never in a collection:

| System | Folder |
|---|---|
| Windows | `%LOCALAPPDATA%\QElectroTech\cache\pdf_import` |
| macOS | `~/Library/Caches/QElectroTech/pdf_import` |
| elsewhere | `$XDG_CACHE_HOME/qelectrotech/pdf_import`, or `~/.cache/qelectrotech/pdf_import` |

`--index-cache <file.json>` names a file instead.

---

## 2. Running it

```bash
export QET_BINARY=/usr/bin/qelectrotech
export QET_COMMON_ELEMENTS_DIR=/usr/share/qelectrotech/elements
python3 tools/pdf_import/pdf_to_qet.py plant.pdf
python3 tools/pdf_import/pdf_to_qet.py plant.pdf recovered.qet --elements /srv/company_elements
```

| Argument | Meaning |
|---|---|
| `<file.pdf>` | the PDF to read |
| `<target.qet>` | where the project goes. Without it: `QET/<name>.qet` in the folder of the PDF |
| `--elements <folder>` | a folder of elements (a user or company collection) to look in as well as the common one. The elements found there are embedded in the project. Repeat the option for more folders |
| `--index-cache <file.json>` | keep the index of the collections in this file |

While it works it prints `PROGRESS <percent> <step>` lines, which a script can
feed to a progress bar. The last line is `done: <project>`. A small run:

```
PROGRESS 10 index (first run: a minute or two)
index: built 9028 definitions in 56.8 s
PROGRESS 35 folios
read: 1 folios in 2.0 s, 782 operations
PROGRESS 80 write
PROGRESS 100 done
done: back.qet
```

### Exit codes

| Code | Meaning |
|---|---|
| `0` | done |
| `1` | the PDF cannot be read, or the collection is missing or holds no element definition |
| `2` | wrong arguments |
| `3` | a PDF QElectroTech did not make |

An error is one line on the standard error starting with `error:`, never a
traceback.

### Which PDFs are read

Only PDFs whose *Creator* is QElectroTech: `QElectroTech` from
`--export-pdf`, `QElectroTech <version>` from **File → Print**. Any other PDF
is refused with a message and exit code 3.

A PDF made with the project attached is **not read**. The attached `.qet` is
written to the target byte for byte, and the output says so:

```
project: the PDF carries its project (demo.qet); written byte for byte, the drawing is not read
```

An attachment whose size or MD5 checksum is not the one it states, or that is
not XML with a `<project>` root, is passed over with a line in the output, and
the next attachment is tried, or else the drawing is read.

---

## 3. What is recognised

| In the PDF | In the project |
|---|---|
| The border, column and row headers and title block | the folio's size and the map from page to scene. Hidden headers are assumed at QElectroTech's 60 and 80 px |
| An element's drawing | the element of the collection drawn alike, with its position, rotation and mirror. Compared exactly first, then with a tolerance |
| The same drawing several times at one place | that many elements |
| A drawing no element of the collection makes | an element of the project only, listed |
| A stroked polyline of horizontal and vertical segments | a conductor, between the terminals its ends touch. Colour, width and dashes are kept |
| A text where the element's label field starts | the element's label |
| A text where an information or text field of the definition starts | that field |
| A text that stands right after a conductor and is centred on it | the conductor's number, set on the whole potential, as the conductor dialog does |
| A text no element, conductor, title block or header drew | a text of the folio, where, turned and sized as in the PDF |
| A title block drawn by a template of the collection | that template, with the title, author, file name, plant, location, revision and folio number read from its cells |

Several details decide how well this works:

- **Definitions drawn alike.** The definition whose terminals lie where the
  wires end wins; then the one whose terminal names the PDF shows; otherwise
  the shortest path in the collection, with a question.
- **The label.** The PDF shows strings, not which field drew them. A text where
  the definition's label field starts is the label; otherwise the largest text
  that looks like one (a word with a letter, not a value such as `63A`, not a
  terminal name). A slave (a contact) gets no label: QElectroTech shows the
  label of its master, so the text stays a text of the element.
- **Wire numbers.** When every potential of a folio shows its number once, the
  folio's option *one text per potential* is set. One potential showing
  different numbers, or one text fitting two conductors, is asked about.
- **Title block templates.** Those of the collection (`titleblocks/` beside the
  common elements, or `QET_COMMON_TBT_DIR`) are recognised when their cells at
  the width drawn are the cells in the PDF and their values give the strings
  drawn. A title block from a template of the project, or one that was changed,
  keeps the default template, with the fields whose label ("Author: ...") names
  one.

### What is not recognised

| Left out | What happens |
|---|---|
| Cross references and folio reports, and the links between masters and slaves | not read yet; the open questions name what was left out per folio |
| Generated tables (summary, parts list), text frames and backgrounds | left out and counted |
| Conductor definition marks in their standard drawing | left out and counted. A mark drawn with a customised style is not told apart from an element |
| Title block dates, the template's own fields, a cell read two ways, a cell string longer than 500 characters | not set, and asked about |
| Single-line conductor marks (phases, neutral, ground) | recognised and listed, not set: the scripting API has no such property |
| A title block on the right | the folio gets it at the bottom, listed |

---

## 4. The open questions file

`<name>_open_questions.txt` starts with counts, then one line per question.
The header of the small run above:

```
Open questions of the PDF import of demo.pdf
Project: demo  ·  1 folios  ·  41 elements of the collection, 7 of the project only, 69 conductors, 0 shapes
Texts: 37 labels, 73 texts of elements without a field, 0 wire numbers, 0 texts of the folio
Title blocks: 1 of 1 folios drawn by a template of the collection, 3 fields set
```

The kinds of line you will see:

| Line | Meaning |
|---|---|
| `symbol at (x, y) matches no element of the collection: kept as an element of the project only` | the drawing is in the project, not linked to a collection element |
| `element of the project only at (x, y): terminal assumed where a wire meets it` | such an element gets a terminal where a wire touches its drawing, or stops up to 6 px short of it |
| `wire end at (x, y) joined to terminal ... 1.0 px away` | every join made with a margin is listed |
| `N elements ...terre.elmt (type terminal) join their terminals into one net` | see *Limits*: the PDF cannot show an element's type |
| `N labels were read from a text that does not stand where the label of the definition does` | every label the second rule sets is listed |
| `N texts drawn with elements match no text field of their definition` | kept as texts of the element, not as information. A text quoted is put on one line and cut after 80 characters |

---

## 5. Limits

These are the README's figures and rules.

| Limit | Value |
|---|---|
| A wire end is joined to a terminal | within 0.05 px; within 1.5 px for older definitions, whose terminals lie 1 px further out |
| An element of the project only gets a terminal | where a wire touches its drawing, or stops up to 6 px short of it (older SFC elements have terminals 5 px off the drawing) |
| An element is put on the 10 px grid | only when it lies within 0.05 px of it. Elements Qt wrote in page coordinates may lie off the grid; they stay where the PDF has them, listed |
| Labels, on the 27 shipped examples | the second label rule finds 638 labels of the originals and sets 375 that differ or that the original did not have |
| Different elements placed at one point | share one transform and cannot be told apart: one element of the project only, and a question |
| Elements drawn only with texts | wires ending on them find no terminal and stay free lines, listed |
| Terminal elements drawn alike | where an older definition is drawn like `borne_continuite`, `borne_finale` or `terre` of the collection, the collection's is taken, which joins its two terminals into one net. `--export-nets` then counts fewer nets in the import than in the original (`schema_indus`: 49 and 28). Every such element is listed |
| A stream in a PDF | inflates to 64 MB at most, 256 MB for all streams of one PDF; an xref longer than the file is ignored and the file scanned for its objects |

The reader checks every count, length and nesting a PDF states before using
it, so a crafted file cannot hang the program or fill the memory; a damaged
stream, character map or page size ends in a message.

> **Third-party data.** QElectroTech does not provide or host any manufacturer
> or third-party data. You are responsible for being allowed to read and
> convert the files you import and for the terms of use of their source;
> elements built from third-party symbols must not be published or
> redistributed unless that source allows it.

---

## 6. Debugging aids

| Command | Writes |
|---|---|
| `python pdf_dump.py <file.pdf> <folder> [--pages 1,3-5]` | per page a JSON of what was read and an SVG in scene coordinates (border red, header cells blue, title block green, texts orange) |
| `python symbol_index.py elements [<other collection>] [--cache <file.json>]` | the index of the collections |
| `python symbol_match.py <file.pdf> <folder> --elements elements [--pages 1,3-5]` | per page `<name>_pNN_symbols.json` and an SVG coloured by how each element was found: green exact, amber with a tolerance, blue from rectangles, red element of the project only, grey what is left |

The tests need no QElectroTech binary:

```bash
python -m unittest discover -s tools/pdf_import -p "test_*.py"
```

---

## See also

- **[Printing and exporting](printing_and_export)** — making the PDF, and
  attaching the project to it
- **[Importing projects](importing_projects)** — the other project importers
  (sPlan, WSCAD, EPLAN, FluidSIM)
- **[CLI reference](cli_reference)** — `--export-pdf` and `--embed-project`
- **[JavaScript Scripting](scripting)** — the API the import drives

> Checked against upstream master `98d04e2a9` on 2026-12-14 (build-fast of that tree). A one-folio PDF exported from `examples/schema_indus.qet` with `--export-pdf` was imported with `pdf_to_qet.py`: progress lines, header counts and open-question lines above are from that run; a PDF exported with `--embed-project` gave its project back (the message above). Limits, exit codes and what is not recognised are read from `tools/pdf_import/README.md` and the code, not measured here.

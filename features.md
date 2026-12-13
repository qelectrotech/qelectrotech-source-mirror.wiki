# QElectroTech Features

Everything you can do with QElectroTech — a powerful, free tool for creating professional electrical diagrams and technical documentation.

## What Makes QET Special

### Open Source & Free
- ✅ **100% free** — No licensing fees, subscriptions, or paywalls
- ✅ **Open source** — Source code available on GitHub (GNU GPL v3)
- ✅ **No vendor lock-in** — You own your files, can use them anywhere
- ✅ **Transparent** — Community-driven development

### Professional Quality
- ✅ **Industrial-grade output** — Used by professionals worldwide
- ✅ **8,200+ professional symbols** — Electrical, logic, hydraulic, pneumatic, fluid systems
- ✅ **Automatic documentation** — Generate bills of materials, nomenclature, wiring lists
- ✅ **Configurable reports** — Customizable for your needs

### Multi-Industry Support
Beyond electrical diagrams, QET handles:
- **Plumbing & water systems**
- **HVAC & climate control**
- **Hydraulics & pneumatics**
- **Home automation (domotics)**
- **PID control systems**
- **Solar & renewable energy**
- **Facility layout & design**
- **And more...**

---

## Core Drawing Features

### Extensive Symbol Library

- **8,200+ built-in symbols** covering:
  - Electrical components (switches, relays, motors, etc.)
  - Logic gates and digital circuits
  - Hydraulic and pneumatic components
  - Fluid system symbols
  - Control and instrumentation symbols
- **Fast search** — Find components instantly
- **Community elements** — Access thousands of user-contributed symbols
- **Custom elements** — Design your own symbols with the element editor

### Diagram Creation & Editing

- **Drag-and-drop placement** — Quickly add elements to canvas
- **Smart routing** — Automatic wire routing between elements
- **Manual control** — Full control over wire paths when needed
- **Point-to-point connectivity** — Precise terminal-to-terminal connections
- **Automatic alignment** — Elements snap to grid for neat organization
- **Multi-sheet projects** — Organize work across multiple pages/diagrams

### Text & Annotations

- **Labels on elements** — Reference designators (S1, R1, M1, etc.)
- **Labels on wires** — Signal names, voltages, identifiers
- **Free text** — Add notes and descriptions anywhere
- **Dynamic text fields** — Auto-populate with project data (%date, %author, etc.)
- **Customizable fonts** — Font, size, color, rotation, alignment
- **Readable texts on turned symbols** — keep the texts drawn in a rotated symbol horizontal (project option) — see [User manual](user_manual)

### Essential Editing Tools

- **Full undo/redo** — Unlimited steps, with keyboard shortcuts
- **Copy/paste/duplicate** — Reuse elements and sections
- **Multi-select** — Edit multiple objects at once
- **Mirror symbols on a sheet** — flip a placed symbol left to right or top to bottom without changing the symbol itself — see [User manual](user_manual)
- **Paste element information** — copy one symbol's label, manufacturer and part number onto others when swapping a symbol — see [User manual](user_manual)
- **Alignment & distribution** — Professional-looking layouts
- **Grid & snap-to-grid** — Precise, organized positioning
- **Keyboard shortcuts** — Power-user navigation; every command can have a key, and you can look a key up — see [Customising QElectroTech](customising)
- **Toolbars your way** — icon size, text under the icons, locked toolbars, each toolbar's buttons, and one **Customize…** window for toolbars, keys and mouse gestures — see [Customising QElectroTech](customising)
- **Show / hide kinds of items** — *Display ▸ Display* hides symbol texts, wire texts, text fields, shapes, pictures, tables or cross-references on every sheet, and leaves them out of printing and export — see [Showing and hiding kinds of items](showing_and_hiding_items)

---

## Professional Documentation

### Automatic Report Generation

**Nomenclature Report**
- Automatically list all elements with reference numbers
- Count quantities of each type
- Extract bills of materials

**Conductor List Report**
- Document all wiring connections
- Export conductor numbering for manufacturing
- Trace signal paths throughout project
- Generate cross-reference documentation

**I/O Documentation**
- Summarize project inputs and outputs
- Create connectivity matrices
- Document electrical relationships

### Configurable Pages & Title Blocks

- **Customizable sheets** — Set headers, columns, rows per page, or pick a paper size (A0–A5, landscape or portrait) to set them in one click — see [Printing and exporting](printing_and_export)
- **[Pictures](pictures)** — drop photos and logos from the file manager onto a sheet, crop them on the sheet, and keep their colours in the dark theme
- **Embedded titleblock editor** — Add project info, author, date
- **Custom variables** — Store project metadata
- **Page styles** — Define look and feel
- **Real-time table of contents** — Auto-generated project index
- **Professional formatting** — Print-ready output

### Data Export & Integration

- **CSV export** — Export element data for parts lists, BOM
- **Nomenclature tables** — Configurable output formats
- **Conductor numbering** — Export for wiring list printers
- **SQLite database** — a working database of each open project for parts lists and reports, and the engineering data inside every `.qetz` file ([The project database](project_database), [Project files](project_files))
- **[Search & Replace](search_and_replace)** — bulk-set properties across a project (not text find/replace)
- **Auto-numbering** — Intelligent conductor and element numbering

---

## Advanced Connectivity Features

### Smart Wiring

- **Automatic connection detection** — Elements connect when aligned
- **Manual routing control** — Adjust wire paths for clarity
- **Wire properties** — Customize color, style, thickness
- **Conductor types** — Define phase, neutral, ground, signal lines
- **Cross-reference generation** — Automatic connectivity documentation

### Element Intelligence

- **Terminal definitions** — Specify connection points on custom elements
- **Master/slave relationships** — Define element interactions
- **Electrical properties** — Track voltage, current, signal type
- **Information storage** — Embed metadata in elements
- **Custom attributes** — Store application-specific data

---

## Export & Output Options

### Multiple Format Support

- **PDF** — Professional documents for sharing, archiving, printing
- **PDF import and the project inside the PDF** — a PDF printed by QElectroTech can be turned back into a project from the command line; the export can carry the project, folio bookmarks and a blinking frame on jump targets — see [PDF import](pdf_import) and [Printing and exporting](printing_and_export#the-project-file-inside-the-pdf)
- **SVG** — Vector format, editable in other design tools
- **Smaller SVGs with photos** — the *SVG: smaller pictures* option (or `--svg-small-pictures`) stores each picture at four times its size on the sheet instead of full resolution — see [Printing and exporting](printing_and_export)
- **PNG/JPG/BMP** — Raster formats for web and documents
- **[DXF](dxf)** — CAD format for collaboration with CAD tools (export, and separate DXF-to-symbol import); symbols can be written as DXF blocks, with their texts and part data as block attributes
- **The same PDF every time** — with `SOURCE_DATE_EPOCH` set, `--export-pdf` writes a byte-identical file for an unchanged project — see [Printing and exporting](printing_and_export)
- **Multiple simultaneous projects** — Work with several files at once

### Professional Printing

- **Print preview** — See output before printing
- **Selective export** — Print specific sheets or all pages
- **Scale control** — Fit to page or print at actual size
- **Multi-page support** — Automatically split large diagrams
- **Color & B&W options** — Control output appearance
- **Mixed portrait and landscape PDFs** — the PDF export gives each sheet a page in its own orientation — see [Printing and exporting](printing_and_export)

---

## Project Organization & Collaboration

### Multi-Page Projects

- **Sheets (pages)** — Create multiple diagrams in one project
- **Types** — Single-line, multiline, control diagrams
- **Organization** — Reorder, rename, delete sheets easily
- **Cross-references** — Link between pages automatically

### Workspace Customization

- **Customizable toolbars** — Arrange tools your way
- **Dockable panels** — Move, hide, float as needed
- **Saved workspaces** — Save and restore your layout
- **Fullscreen mode** — Maximize working area

### Team Collaboration

- **Portable project files** — `.qetz` (zipped, compact, the default) or `.qet` (XML); email or share easily — see [Project files](project_files)
- **Version control integration** — Works with Git, SVN
- **File sharing** — Network drives, cloud storage compatible
- **Import/merge** — Combine work from multiple contributors
- **Concurrent editing** — Multiple users on different sheets

---

## Internationalization & Accessibility

### Multi-Language Support

- **25+ languages** — Interface translated for worldwide use
- **Multilingual documentation** — Manuals in multiple languages
- **International standards** — IEC 81346 compliance
- **Regional variants** — European, US, and other conventions
- **Community translations** — Volunteer translation efforts

### User Interface Features

- **Customizable display** — Font size, colors, themes
- **Dark mode** — Easy on the eyes
- **Keyboard navigation** — Full control without mouse
- **Zoom support** — Magnify interface and diagrams
- **Right-click context menus** — Quick access to commands

---

## Performance & Scalability

### Handle Large Projects

- **Efficient rendering** — Smooth performance with 100+ elements
- **Responsive interface** — No lag during editing
- **Fast zoom** — Instant magnification and fit-to-view
- **Big projects open fast** — folios are built when first shown, and photos are decoded in parallel — see [Project files](project_files)
- **Quick saves** — Fast file I/O even for large projects
- **Memory efficient** — Optimized for modern computers

### Stability & Reliability

- **Robust error handling** — Graceful error messages
- **Undo/redo safety** — Complete action history
- **Crash recovery** — a copy of each changed project every 20 minutes, the last three kept; optional autosave (off by default)
- **Data validation** — Prevent corrupt projects

---

## Customization & Extension

### Create Custom Elements

- **Element editor** — Design symbols visually
- **Terminal definition** — Specify connection points
- **Graphics support** — Draw shapes, lines, text, circles
- **Dynamic text** — Add variable fields to elements
- **Package for sharing** — Distribute custom element libraries

### Script & Automation

- **Headless command line** — Export PDF, images, BOM, wiring lists, nets and
  cross-references without opening a window
- **Batch operations** — Loop the CLI over many projects, with real exit codes
- **Open formats** — `.qet` and `.elmt` are plain XML, and a `.qetz` is a zip
  holding that XML plus an SQLite database, so external tools can read and write them
- **Integration** — Combine with other tools
- **JavaScript scripting** — `--run` a script against a project, or store it as a button with an icon in the menu and toolbar; off until you allow it — see [JavaScript Scripting](scripting) and [Script buttons](script_buttons)
- **AI assistants** — an assistant can place symbols so wires come out straight, route wires around symbols, score how tidy a drawing is, size sheets for A0–A5, Letter, Legal or Tabloid paper, and follow your own house style. In live mode it works in your open window and can create, open, save, close and print projects, asking before it prints. See [MCP server](mcp_server), [Live mode](assistant_live_mode) and [Connecting an AI assistant](ai_assistants#your-house-style)

There is no plugin system; see **[Automating QElectroTech](api_reference)**.

### Element Libraries

- **Organize collections** — Group related symbols
- **Community repository** — Access 8,200+ community elements
- **Private libraries** — Create company-specific elements
- **Import/export** — Share element sets with team

---

## Real-World Use Cases

### Industrial & Manufacturing
- CNC machine controls and automation
- Manufacturing equipment wiring
- Assembly line control systems
- PLC automation and robotics
- Process control diagrams

### Automotive
- Vehicle electrical systems
- Wiring harness documentation
- Control module integration
- Power distribution schemes

### Energy & Power
- Photovoltaic (solar) systems
- Solar thermal installations
- Power distribution networks
- Energy management systems
- Grid integration

### Building & Facilities
- Home electrical panels
- Smart home automation (domotics)
- Building control systems
- KNX home automation
- RV/vehicle electrical systems

### Professional Services
- Engineering consulting
- System design documentation
- Installation planning
- Maintenance documentation

### Education
- Student learning
- Curriculum support
- Laboratory documentation
- Training materials

---

## Standards & Compliance

### International Standards Support

- **IEC 81346** — International classification system
- **European standards** — DIN, CENELEC compliance
- **ISO compatibility** — Work with standards-based workflows
- **Customizable** — Adapt to organization-specific standards

### File Format Standards

- **XML-based** — Industry-standard data format
- **Open format** — Not proprietary or encrypted
- **Readable** — Human-readable and tool-friendly
- **Stable** — Backward-compatible file format
- **Future-proof** — Your files work forever

---

## Comparison: Why QET?

| Feature | QET | Commercial CAD |
|---------|-----|---|
| **Cost** | Free | $500–$5000+ |
| **Source Code** | Open | Proprietary |
| **File Format** | Open XML | Proprietary |
| **Symbols** | 8,200+ | Variable |
| **Multi-platform** | Windows, Mac, Linux | Platform-dependent |
| **Learning Curve** | Gentle | Steep |
| **Community** | 3,700+ active users | Vendor support |
| **Customization** | Full | Limited |

---

## Vision for the Future

QElectroTech continues to evolve with:

- **Qt6 modernization** — Updated framework for better performance
- **Enhanced automation** — More scripting capabilities
- **Better collaboration** — Improved multi-user workflows
- **Performance** — Faster rendering and responsiveness
- **Community features** — More element libraries and templates

See **[Development Roadmap](development_roadmap)** for details.

---

## Get Started Today

- **[Quick Start Guide](quick_start_guide)** — 10-minute tutorial
- **[User Manual](user_manual)** — Complete reference
- **[Download](https://qelectrotech.org/downloads/)** — Get QET now
- **[Community](community)** — Meet other users

Ready to create professional diagrams?

# User Manual

Complete reference guide for using QElectroTech to create electrical diagrams, schematics, and automation drawings.

## Table of Contents

1. [Basics](#basics)
2. [Interface Overview](#interface-overview)
3. [Projects & Folios](#projects--folios)
4. [Working with Elements](#working-with-elements)
5. [Drawing Wires & Conductors](#drawing-wires--conductors)
6. [Text, Labels & Annotations](#text-labels--annotations)
7. [Schema Editing & Formatting](#schema-editing--formatting)
8. [Reports & Documentation](#reports--documentation)
9. [Export & Printing](#export--printing)
10. [Preferences & Settings](#preferences--settings)
11. [Advanced Topics](#advanced-topics)
12. [Troubleshooting](#troubleshooting)

---

## Basics

### Launching QElectroTech

**Linux/macOS/Windows:**
- Double-click the QElectroTech application
- Or launch from terminal: `qelectrotech`

**Platform-Specific:**
- **Linux:** Also available via package manager (`apt install qelectrotech`)
- **macOS:** Drag from Applications to Dock for easy access
- **Windows:** Pin to Start menu or desktop for quick launch

### Quitting the Application

- **File → Exit** (or File → Quit)
- Close the main window
- Save your projects before quitting

### Getting Help Inside QET

- **Help → Manual** — Opens the official PDF manual
- **Help → About** — Shows version and credits
- Right-click on elements for context help

---

## Interface Overview

### Main Workspace

```
┌─────────────────────────────────────────────────────────┐
│ Menu Bar (File, Edit, View, Insert, Tools, Help)      │
├─────────────────────────────────────────────────────────┤
│  Toolbar (Select, Wire, Text, Shapes, etc.)           │
├─────────┬─────────────────────────────┬─────────────────┤
│ Project │                             │  Elements Panel │
│ Panel   │   DIAGRAM CANVAS            │  (Search & Browse)
│         │   (Your drawing area)       │                 │
│ (Folios)│                             │  Properties     │
│         │                             │  (Selected item)│
├─────────┴─────────────────────────────┴─────────────────┤
│ Status Bar (Coordinates, Zoom, Current Mode)          │
└─────────────────────────────────────────────────────────┘
```

### Key Panels

**Elements Panel (Right Side)**
- Search box for finding components
- Categories for browsing
- Drag elements onto canvas
- Shows "Master" elements and connections info

**Project Panel (Left Side)**
- Lists all folios (pages) in your project
- Add new folios (diagrams)
- Organize and rename folios
- Right-click for folio properties

**Toolbar**
- **Selection Tool** — Select and move objects
- **Wire Tool** — Draw electrical connections
- **Text Tool** — Add labels and annotations
- **Shape Tools** — Add rectangles, circles, polygons
- **Zoom Controls** — Magnify/reduce view

**Preferences Panel (Windows Menu)**
- Show/hide panels as needed
- Customize workspace layout
- Save custom workspaces

### Customizing Your Workspace

- **View → Panels** — Show/hide side panels
- **View → Toolbars** — Show/hide toolbars
- Drag panels to reposition
- Double-click panel tabs to float/dock

---

## Projects & Folios

### Creating a New Project

1. **File → New Project**
2. **Project Settings:**
   - **Page Size:** Choose A4, A3, Letter, Legal, or custom
   - **Orientation:** Portrait or Landscape
   - **Margin settings** (if needed)
3. Click **OK**
4. Your blank project is ready

### Understanding Folios

A **folio** is a single page/diagram within your project.

**Folio Types:**

- **Single-line diagram** — Simplified representation (most common)
- **Multiline diagram** — Detailed connection details
- **Control diagram** — Logic and control circuits

To create a new folio:
- Right-click in Project panel → **New Folio**
- Choose folio type
- Set title and properties

### Organizing Your Project

- **Rename folios:** Right-click folio → **Rename**
- **Reorder folios:** Drag & drop in Project panel
- **Delete folios:** Right-click → **Delete** (confirm)
- **Folio properties:** Right-click → **Properties**
  - Title block information
  - Scale and print settings
  - Author and date

### Opening & Saving Projects

**Opening:**
- **File → Open Recent** — Quick access to recent projects
- **File → Open** — Browse for .qet files
- **Ctrl+O** (or Cmd+O) — Keyboard shortcut

**Saving:**
- **File → Save** — Save current project (Ctrl+S)
- **File → Save As** — Save with new name
- **Auto-save** — Configure in Preferences

**File Format:**
- QElectroTech projects are saved as `.qet` files
- XML-based format, human-readable
- Can be opened in text editor if needed

---

## Working with Elements

### Finding Elements

**Search Method:**
1. Type in the **search box** at top of Elements panel
2. Results appear instantly as you type
3. Click element to select it for placement

**Browse by Category:**
1. Expand categories in Elements panel
2. Categories organized by electrical type (switches, relays, etc.)
3. Sub-categories for specific component families

**Common Categories:**
- 01_Misc — Miscellaneous symbols
- 03_Control — Control devices and logic
- 04_Energy — Power generation and distribution
- 10_Electrical — Standard electrical components

### Placing Elements

**Drag & Drop:**
1. Click and hold an element in Elements panel
2. Drag onto your canvas
3. Release to place
4. Element appears at cursor position

**Multiple Placements:**
- Don't release from Elements panel, just click canvas multiple times
- Convenient for adding many of the same element

**Smart Rotation:**
- Place element at rough angle
- Right-click → **Rotate 90°** to adjust
- Or select element and press **R**

### Selecting Elements

**Single Select:**
- Click on element with Selection tool

**Multi-Select:**
- Hold **Ctrl** (or Cmd on Mac) and click elements
- Or drag a selection box around multiple elements

**Select All:**
- **Edit → Select All** (Ctrl+A)
- Or use **Ctrl+A**

### Moving & Positioning Elements

**Move:**
1. Click element to select (handles appear)
2. Drag to new position
3. Hold **Shift** to constrain to horizontal/vertical

**Precise Positioning:**
- Use **arrow keys** to nudge selected elements
- Hold **Shift** for larger jumps

**Snap to Grid:**
- Elements snap to grid by default
- Toggle grid snap: **View → Snap to Grid**
- Adjust grid size: **Preferences → Grid**

### Duplicating Elements

**Copy & Paste:**
1. Select element(s)
2. **Ctrl+C** to copy
3. **Ctrl+V** to paste (appears offset from original)
4. Drag to final position

**Quick Duplicate:**
1. Select element
2. **Edit → Duplicate**
3. New copy appears nearby

### Rotating & Flipping

**Rotate:**
- Select element
- Right-click → **Rotate 90°**
- Or press **R** and click to rotate

**Flip:**
- Right-click → **Flip Horizontally** or **Flip Vertically**
- Or use **H** or **V** shortcuts

### Grouping & Locking

**Lock Position:**
- Select element
- Right-click → **Lock position** (prevents accidental moves)
- Unlock same way to allow movement

**Lock Appearance:**
- Lock text, style, or connections
- Right-click → **Properties** for locking options

### Deleting Elements

- Select element(s)
- Press **Delete** key
- Or right-click → **Delete**
- Use **Ctrl+Z** to undo deletion

---

## Drawing Wires & Conductors

### Understanding Conductors

A **conductor** is an electrical connection between elements (the wires/lines).

**Types:**
- **Single-line** — Simplified representation
- **Multiline** — Individual conductor lines shown

### Drawing Wires

**Basic Wire Drawing:**
1. Click the **Wire Tool** (lightning bolt icon)
2. Click on a **terminal** (connection point on element)
3. Move mouse to destination terminal
4. Click to complete the wire
5. Wire is drawn, automatically routed

**Multi-Segment Wires:**
1. Click first terminal (start point)
2. Click intermediate points for routing
3. Click final terminal (end point)
4. Press **Escape** to finish

**Wire Routing:**
- Automatic routing typically creates orthogonal (right-angle) paths
- Click waypoints to control path
- Press **Escape** to abandon wire

### Editing Wires

**Modify Wire Path:**
1. Select wire (click on it)
2. Drag waypoints to adjust routing
3. Right-click waypoint to remove it

**Delete Wire:**
- Select wire
- Press **Delete**

**Split Wire:**
- Click wire with Wire tool to add connection point
- Place element on wire to split automatically

**Join Wires:**
- Wires joining at terminal automatically connect
- No manual joining needed

### Wire Properties

**Change Wire Appearance:**
1. Right-click wire
2. Select **Properties**
3. **Modify:**
   - Color (from color palette)
   - Style (solid, dashed, dotted)
   - Thickness (line width)

**Conductor Properties:**
1. Right-click wire
2. Select **Conductor Properties**
3. **Set:**
   - Conductor type (phase, neutral, ground, etc.)
   - Electrical properties
   - Numbering scheme

---

## Text, Labels & Annotations

### Adding Text Labels

**Text Tool Method:**
1. Click **Text Tool** (A icon) in toolbar
2. Click on canvas where you want text
3. Type your text
4. Click elsewhere to finish

**Quick Labels on Elements/Wires:**
1. Double-click element or wire
2. Type text (e.g., "S1" for switch 1)
3. Press **Enter**
4. Label appears on object

### Labeling Wires

Common wire labels:
- **Signal names:** "L1", "L2", "N", "PE" (ground)
- **Voltage:** "24V AC", "12V DC"
- **Function:** "Enable", "Reset", "Alarm"

To add wire label:
1. Double-click wire
2. Type label text
3. Press **Enter**

### Labeling Elements

Common element labels:
- **Reference designator:** "S1" (switch 1), "R1" (relay 1), "M1" (motor 1)
- **Component value:** "100kΩ", "10µF"
- **Description:** "Power Switch", "Start Button"

To add element label:
1. Double-click element
2. Type reference (e.g., "Q1")
3. Press **Enter**

### Dynamic Text Fields

Use variables that auto-populate:

- **%id** — Element ID/reference number
- **%label** — Element label
- **%comment** — Comment text
- **%author** — Project author
- **%date** — Current date
- **%filename** — Project filename

Example: Add text "%date" and it displays today's date automatically.

### Text Formatting

**Font & Style:**
1. Select text element
2. Right-click → **Properties**
3. **Configure:**
   - Font family (Arial, Times, etc.)
   - Size (points)
   - Color
   - Orientation (horizontal, vertical, 45°, etc.)

---

## Schema Editing & Formatting

### Selection & Organization

**Select All Objects:**
- **Edit → Select All** (Ctrl+A)

**Select by Type:**
- **Edit → Select** (submenu for selecting specific types)

**Multi-Select Tips:**
- Hold **Ctrl** and click to add to selection
- Shift+click to select range
- Drag box to select all within box

### Alignment & Distribution

**Align Objects:**
1. Select multiple objects
2. Right-click → **Align**
3. Choose: Left, Right, Top, Bottom, Center

**Distribute Spacing:**
1. Select objects (3 or more)
2. Right-click → **Distribute**
3. Evenly space horizontally or vertically

### Grid & Snap Features

**Grid Settings:**
- **View → Snap to Grid** — Toggle snapping on/off
- **Preferences → Grid** — Adjust grid size
- Smaller grid = finer positioning; larger = faster placement

**Alignment Tips:**
- Enable snap for neat, aligned diagrams
- Disable for free placement
- Toggle with keyboard shortcut

### Undo & Redo

**Undo:**
- **Ctrl+Z** (or Cmd+Z on Mac)
- **Edit → Undo** from menu
- Undo multiple steps repeatedly

**Redo:**
- **Ctrl+Y** (or Cmd+Shift+Z on Mac)
- **Edit → Redo** from menu
- Redo multiple steps repeatedly

### Zoom & Pan

**Zoom Methods:**
- **Scroll wheel:** Up to zoom in, down to zoom out
- **+/-** keys: Magnify or reduce
- **Ctrl+Scroll:** Fine zoom control
- **View → Zoom → Fit to Page:** Auto-fit diagram

**Pan (Move View):**
- **Middle mouse button:** Click and drag to pan
- **Space + drag:** Hold space and drag to pan
- **Arrow keys:** Nudge view (when nothing selected)

---

## Reports & Documentation

### Generating Reports

Reports automatically create documentation from your schema:

**Available Reports:**
1. **Nomenclature** — List of all elements with reference numbers
2. **Conductor List** — All wires with connections and properties
3. **I/O Documentation** — Inputs and outputs summary

**Creating a Report:**
1. **Project → Reports**
2. Select report type
3. **Configure options** (what to include)
4. Generate (exports to file)

---

## Export & Printing

### Printing Diagrams

**Print Preview:**
1. **File → Print Preview**
2. See how diagram will print
3. Adjust settings if needed

**Print Settings:**
1. **File → Print**
2. **Configure:**
   - Page size and orientation
   - Color or black & white
   - Scale (fit to page, actual size, etc.)
3. Print to printer or PDF

### Exporting Diagrams

**Export Formats:**
- **PDF** — Professional documents, best for sharing
- **PNG** — Raster image, good for web
- **SVG** — Vector format, editable in other software
- **[DXF](dxf)** — CAD format for collaboration (outlines and text only, see limitations)

**Export Process:**
1. Select folio(s) to export
2. **File → Export**
3. Choose format and location
4. Configure export options
5. Click **Export**

---

## Preferences & Settings

### Display & Appearance

**Preferences → Display:**
- Language selection
- Theme (light/dark)
- Font size and rendering
- Color scheme

### Project Settings

**Preferences → Projects:**
- Default page size
- Margin settings
- Default conductors
- Auto-numbering rules

### Grid & Snap

**Preferences → Grid:**
- Grid size
- Show/hide grid
- Snap distance
- Grid line style

---

## Advanced Topics

### Creating Custom Elements

**[Using the element editor](element_editor)** covers drawing an element in
QET's built-in editor — tools, terminal placement, and the save-time checks.
**[Linking elements](element_linking)** covers making it a master, slave or
terminal. **[Elements XML](elements_XML)** documents the resulting file
format directly, for anyone generating `.elmt` files without the editor.

### Element Collections & Libraries

- Organize custom elements
- Create private libraries
- Share with team or community
- Access community element repository

### Multi-User Workflows

- Save .qet files to shared storage (network drive)
- Use version control (Git) for diagrams
- Collaborate with team members
- Merge changes when working in parallel

### Scripting & Automation

QET has **no embedded scripting language**. Automation is done from the outside:

- the **headless command line** — `--export-pdf`, `--export-bom`,
  `--export-wiring` and more, with real exit codes for use in scripts
- **direct XML editing** — `.qet` and `.elmt` are plain XML

See **[Automating QElectroTech](api_reference)** and the
**[CLI Reference](cli_reference)**.

---

## Troubleshooting

### Common Issues

**"Element won't connect to wire"**
- Click directly on terminal (small dot)
- Not all points on element are connectable
- Check element properties for terminal definitions

**"Wires crossing without connecting"**
- Wires only connect at terminals
- Crossing lines don't automatically join
- Use explicit connection at terminal points

**"Diagram is slow/laggy"**
- Large projects with many elements slow responsiveness
- Reduce zoom level to improve performance
- Disable grid display if not needed
- Close unnecessary panels

**"File won't open"**
- Corrupted file or compatibility issue
- Try opening in text editor to check XML validity
- Restore from backup if available

---

## Keyboard Shortcuts

| Action | Windows/Linux | macOS |
|--------|---|---|
| New | Ctrl+N | Cmd+N |
| Open | Ctrl+O | Cmd+O |
| Save | Ctrl+S | Cmd+S |
| Print | Ctrl+P | Cmd+P |
| Undo | Ctrl+Z | Cmd+Z |
| Redo | Ctrl+Y | Cmd+Shift+Z |
| Select All | Ctrl+A | Cmd+A |
| Copy | Ctrl+C | Cmd+C |
| Paste | Ctrl+V | Cmd+V |
| Delete | Delete | Delete |
| Rotate | R | R |
| Zoom In | + | + |
| Zoom Out | - | - |
| Fit to Page | Ctrl+0 | Cmd+0 |

---

## More Resources

- **[Quick Start Guide](quick_start_guide)** — Getting started
- **[Tips & Tricks](tips_and_tricks)** — Advanced workflows
- **[FAQ](faq)** — Common questions
- **[Official Manual](https://qelectrotech.github.io/qelectrotech-doc/)** — Full documentation
- **[Forum](https://forum.qelectrotech.org/)** — Community help

---

## Getting Help

- **[FAQ](faq)** — Quick answers
- **[Forum](https://forum.qelectrotech.org/)** — Ask the community (very active!)
- **[Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Report bugs
- **[Creating Elements](elements_XML)** — Build custom components

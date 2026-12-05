# Shapes on a sheet: lines, rectangles, polygons and curves

Besides symbols and wires, a sheet can carry plain drawn shapes: a frame
round part of a circuit, an outline of a cabinet, an arrow, a hatched area. They
are drawing only. They have no terminals, take no part in numbering or
reports, and nothing connects to them.

This page covers drawing each kind, the handles that reshape a shape once it
is drawn, and the right-click menu, which is where polygons and curves get
their points and nodes. Arcs and the fillet tool have a page of their own,
[Arcs and curved wires](drawing_arcs).

| Topic | § |
|---|---|
| Drawing a shape | [1](#1-drawing-a-shape) |
| Polygons | [2](#2-polygons) |
| Curves | [3](#3-curves) |
| Reshaping: the handle modes | [4](#4-reshaping-the-handle-modes) |
| The right-click menu | [5](#5-the-right-click-menu) |
| Line, filling and layer | [6](#6-line-filling-and-layer) |

---

## 1. Drawing a shape

Every shape is in **Edit → Add**:

| Command | Status bar tip | How to draw it |
|---|---|---|
| **Add line** | Add a line to the current sheet | click the start, click the end |
| **Add a rectangle** | Adds a rectangle on the current sheet | click one corner, click the opposite corner. **Shift** makes a square, **Ctrl** draws from the centre |
| **Add an ellipse** | Add an ellipse to the current sheet | as a rectangle. **Shift** makes a circle, **Ctrl+Shift** a circle round the first click |
| **Add an arc** | Adds an arc on the current sheet | see [Arcs and curved wires](drawing_arcs) §1 |
| **Add a polygon** | Adds a polyline to the current sheet | §2 |
| **Add a curve** | Adds a Bézier curve to the current sheet | §3 |
| **Add a fillet** | Rounds the corner between two lines of the current sheet | see [Arcs and curved wires](drawing_arcs) §5 |

While a tool is active the status bar says what the next click does. Points
snap to the grid; hold **Ctrl** while clicking to place a point freely. A right
click cancels a line, rectangle or ellipse before it is finished.

---

## 2. Polygons

**Edit → Add → Add a polygon** draws an open or closed line of straight
segments:

| Action | Result |
|---|---|
| left click | places the next point |
| double-click, or **Enter** | finishes the polygon |
| right click | takes back the last point; with fewer than three points placed, cancels the polygon. With none placed, leaves the tool |

To draw a **closed** polygon, finish with a double-click on the first point:
the last segment then joins it. An open polygon can be closed later with
**Closed shape** in its properties (§6).

---

## 3. Curves

**Edit → Add → Add a curve** draws a path that can mix straight and curved
parts. The status bar shows: *Click: corner point. Click-drag: curve point.
Click on the first point: close. Esc/Enter: finish. Right-click: undo the last
point.*

| Action | Result |
|---|---|
| click | a **corner point**: the path turns sharply there |
| click and drag | a **curve point**: the drag pulls out its two handles, which shape the curve on both sides |
| click on the first point | closes the curve |
| **Esc** or **Enter** | finishes it open. With fewer than two points placed, **Esc** cancels instead |
| double-click | finishes it at that point |
| right click | takes back the last point |

The tool stays active after a curve is finished, ready for the next one: pick
the selection arrow to stop drawing.

---

## 4. Reshaping: the handle modes

Select a shape and it shows handles. **Click the shape again** to switch to its
next set of handles; the status bar names the mode and what the next click
switches to.

| Shape | Modes, in order |
|---|---|
| Rectangle | **Size** → **Rounded corners** → **Rotation/Skew** |
| Curve | **Size** → **Node editing** → **Rotation/Skew** |
| Line, ellipse, polygon | **Size** → **Rotation/Skew** |

| Mode | Handles |
|---|---|
| **Size** | rectangle and ellipse: drag a corner or edge to resize. **Ctrl** resizes from the centre, **Shift** keeps the proportions, **Alt** detaches the shape into a polyline. The ellipse's turquoise point turns it into an arc. Line: drag an end. Polygon and curve: drag a point |
| **Rounded corners** | drag the purple point to round the rectangle's corners |
| **Node editing** | drag a curve's handles, or the curve itself, to bend it. **Alt** breaks the tangent so the two sides of a node move apart. Alt+drag on a corner point pulls handles out of it, making it a curve point. Right-click: the node menu (§5) |
| **Rotation/Skew** | drag a corner (or a point or an end) to turn the shape, **Shift** in 15° steps. Drag an edge to skew it. The red point is the centre of rotation; drag it to move the centre |

In every mode **Ctrl** while dragging places freely, off the grid. The same
modifier keys are listed on [Mouse modifiers](mouse_modifiers) §4.

---

## 5. The right-click menu

Right-clicking a selected shape (the only thing selected) adds these
commands above the usual ones:

| Command | On | What it does |
|---|---|---|
| **Add a point** | polygon | a new point where you right-clicked |
| **Delete this point** | polygon with more than two points, right-clicked on a point | removes it |
| **Add a point** | curve | a new node on the curve where you right-clicked, without changing its shape |
| **Nearest node → Smooth** | curve | the node nearest the click keeps its two handles in line, each its own length: the curve passes through smoothly |
| **Nearest node → Symmetric** | curve | in line and the same length: the curve bends the same on both sides |
| **Nearest node → Corner** | curve | the two handles move independently: a sharp turn |
| **Delete the nearest node** | curve with more than two nodes | removes the node nearest the click |
| **Convert to Bézier curve** | ellipse, or rectangle with rounded corners | turns it into a curve with the same outline, which can then be edited node by node |
| **Convert to polyline** | rectangle with square corners | turns it into a four-point polygon |
| **Horizontal mirror**, **Vertical mirror** | every shape | flips it left to right or top to bottom |

The node menu acts on the node **nearest** to where you right-clicked, so you
do not need to hit a small handle exactly. The current kind of that node is
ticked.

---

## 6. Line, filling and layer

With one shape selected, the **Selection properties** panel shows:

| Group | Sets |
|---|---|
| **Line** | **Type** (solid, dashed…), **Thickness**, **Color** |
| **Filling** | **Style** and **Color** (not for a line) |
| **Closed shape** | polygon and curve: joins the last point to the first |
| **Lock Position** | the shape can no longer be moved by mistake |
| **Layer** | which layer it is on — see [Layers](layers) |

**Edit → Depth** puts selected shapes, symbols and pictures in front of or
behind each other:

| Command | Key | What it does |
|---|---|---|
| **Bring to front** | Ctrl+Shift+Home | in front of everything else on the sheet |
| **Raise** | Ctrl+Shift+Up | one step forward |
| **Lower** | Ctrl+Shift+Down | one step back |
| **Send backward** | Ctrl+Shift+End | behind everything else |

Terminals always stay on top, so a filled shape never hides where a wire
connects. Each change is one undo step, *Change the depth*.

Shapes can be copied in format with the format painter — see
[Drawing aids](drawing_aids) §9.

---

## See also

* [Arcs and curved wires](drawing_arcs) — the Arc tool and the fillet
* [Mouse modifiers](mouse_modifiers) — Shift, Ctrl and Alt while dragging
* [Grouping items](grouping_items)
* [Aligning items](aligning_items)
* [Layers](layers)

> Checked against build `7d5728e20` on 2026-12-05 (by hand: the **Edit → Add** menu and the curve tool's status bar text and points on that build; the handle modes, the right-click menu and the depth commands read from source, `qetshapeitem.cpp`, `diagrameventaddshape.cpp`, `diagrameventaddpath.cpp`, `diagram.cpp`).

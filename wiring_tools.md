# Wiring tools: automatic connections, the Connections toolbar and chained reports

Tools that draw or maintain wires for you. Terminal strips, bridges and
terminal labels are on [Terminal strips](terminal_strips).

| Tool | Section |
|---|---|
| A project in which terminals in line connect by themselves | [1](#1-projects-with-automatic-connections) |
| Corners, T-junctions, interruption points and cross-references in one click | [2](#2-the-connections-toolbar) |
| Folio reports chained over three or more folios | [3](#3-chained-folio-reports) |
| A cable drawn across wires, from a script | [4](#4-a-cable-across-wires-from-a-script) |

---

## 1. Projects with automatic connections

*File → New project with automatic connections* creates a second kind of
project. Its kind is chosen once, when it is created; *Automatic connections
(chosen when the project is created)* then only shows, ticked and greyed out,
that the project is of this kind.

In such a project:

* **Terminals in line connect to the next free terminal they face**, with a
  wire, and are disconnected again when you move them out of line. Wires made
  this way follow when symbols move.
* *Connect aligned terminals on this folio* connects every free terminal of the
  folio to the next free terminal it faces, once, on demand. It has a shortcut
  entry (*Diagram editors*) with no key assigned by default.

An ordinary project is unchanged. Wires you draw yourself stay yours.

---

## 2. The Connections toolbar

The **Connections** toolbar adds, with one click, the pieces that join wires.
The kinds are:

| Kind | Piece |
|---|---|
| Corner | an angle between two wires |
| T-junction, with its mirrored form and branch left / right | a branch off a wire |
| Interruption point | a wire that continues elsewhere |
| Report outgoing / incoming | the cross-reference to another folio |

Each button's menu chooses which symbol it places:

| Menu entry | Meaning |
|---|---|
| **Use the symbol highlighted in the collection** | The symbol selected in the collection panel is used. If none is, you are told: *Highlight a symbol in the collection first.* |
| **Default symbol** | The built-in symbol. |

Every button is a command with a shortcut entry (*Diagram editors*), none
assigned by default, and the toolbar can be changed in
[Customising QElectroTech](customising).

In *Settings → General*, an option makes a corner or T-junction placed where one
already stands **take its place**, its wires going to the new one. Unticked by
default: both stay.

---

## 3. Chained folio reports

With **Enable chained folio reports for report elements** ticked, folio report
elements with the same label are chained in a forward / backward sequence, so a
wire can run across **three or more folios**, each report pointing to the next
and the previous.

It is set in two places:

* *Settings → General*: the default. New projects get it ticked.
* The project's own properties: the same tick box, per project.

See [Linking wires across pages](folio_links).

---

## 4. A cable across wires, from a script

`qet.addCable` draws a cable the way the cable tool does: the line from
`(x1, y1)` to `(x2, y2)` on the folio becomes the cable's trunk, and **every
wire the line crosses becomes the next core, in order along the line**, with
the colour the core list gives for that place. It is one undo step.

```javascript
// cable W1 across the wires between (100, 200) and (300, 200) on folio 0
var uuid = qet.addCable(0, "W1", "LiYY 4x1", ["BN", "BU", "BK", "GNYE"], "12 m",
                        100, 200, 300, 200);
```

| Argument | Meaning |
|---|---|
| `folioIndex` | the folio |
| `designation` | the cable's name; empty takes the next free name |
| `type` | the cable type |
| `coreColors` | colours, in order along the line |
| `length` | the length, as text |
| `x1, y1, x2, y2` | the two ends of the line |

It returns the cable's uuid, or an empty string. A wire already held by another
cable is **not** taken from it: the call is refused, because a script cannot
answer the question the tool's dialog asks (whether to move it). `qet.cables()`
lists the cables of the project. The `qet` MCP server offers the same, see
[MCP server](mcp_server) and [Scripting](scripting).

---

## See also

* [Terminal strips](terminal_strips)
* [Wires per terminal](wires_per_terminal)
* [Conductors](conductors)
* [Linking wires across pages](folio_links)

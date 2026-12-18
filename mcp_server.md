# MCP server

Let an AI assistant (Claude, or any other MCP client) read and verify
QElectroTech projects directly, instead of reasoning from a screenshot: what
a project contains, what an edit actually changed, and what a whole corpus
of projects contains.

It lives at `misc/qet-mcp/qet_mcp.py` in the source tree — a small stdio
[Model Context Protocol](https://modelcontextprotocol.io/) server, Python
3.9+ and the standard library only, no MCP SDK dependency. Added in
[PR #969](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/969);
its scripting-API foundation landed alongside in
[PR #970](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/970).
Both merged 2026-09-21.

---

## Why this exists

Verifying a change by screenshot is unreliable, and this tool exists because
that unreliability produced two wrong conclusions in one review session:

- A drag of a multi-element selection *looked* like it had left the symbols
  behind and detached their labels. Diffing the saved file showed all four
  elements had moved by an identical `(0, -80)` and **no label had moved at
  all**. A bug report was one step away from being filed.
- An "Apply" button *looked* like it did nothing. It was disabled, because a
  required field was empty.

Both times the pixels misled and the model told the truth. So the tools here
read the model — the project XML and, where one exists, the project
database — instead of the rendered scene.

Most tools parse the `.qet`/`.elmt` file directly: fast, no display needed,
immune to a stray dialog. Two (`qet_export`, `qet_edit`) launch
QElectroTech itself, in an isolated sandbox, because exporting and editing
through the real application is the only way to get the real behaviour —
see **[JavaScript Scripting](scripting)** for the engine `qet_edit` and
`qet_query` drive underneath.

---

## Installation

```bash
# from the QElectroTech source tree
python3 misc/qet-mcp/qet_mcp.py --list   # list the tools and exit
python3 misc/qet-mcp/qet_mcp.py          # speak MCP on stdin/stdout
python3 misc/qet-mcp/qet_mcp.py --call qet_project_info '{"path": "drawing.qet"}'   # run one tool and exit
```

Register it with an MCP client — for Claude Code or Claude Desktop, a
`mcpServers` block:

```json
{
  "mcpServers": {
    "qet": {
      "command": "python3",
      "args": ["/path/to/qelectrotech/misc/qet-mcp/qet_mcp.py"],
      "env": {
        "QET_MCP_WORKSPACE": "/home/you/drawings",
        "QET_ENABLE_SCRIPTING": "1"
      }
    }
  }
}
```

Nothing to build, nothing to `pip install` — the two environment variables
above are the only setup that matters, and both are covered below.

---

## Using it without Claude Code

Added in
[PR #1128](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1128).

A chat assistant in a web browser — claude.ai, or any other web chat —
cannot start a program on your computer, so it cannot run this server.
There are two ways round that.

### In the Claude desktop app

The Claude desktop app for Windows and macOS runs local MCP servers, and
it uses the same account as the website. All the tools work, including
`qet_edit` and `qet_export`, because QElectroTech runs on your own
machine.

1. Install Python 3.9 or later. Nothing else is needed.
2. In the desktop app, open **Settings → Developer → Edit Config**. This
   opens `claude_desktop_config.json`.
3. Add the server, with your own paths:

   ```json
   {
     "mcpServers": {
       "qet": {
         "command": "python",
         "args": ["C:\\path\\to\\qelectrotech\\misc\\qet-mcp\\qet_mcp.py"],
         "env": {
           "QET_MCP_WORKSPACE": "C:\\Users\\you\\Documents\\drawings",
           "QET_ENABLE_SCRIPTING": "1"
         }
       }
     }
   }
   ```

   On macOS use `python3` and ordinary `/` paths. In JSON every `\` in a
   Windows path is written `\\`.
4. Quit the app completely and start it again. The tools appear under the
   chat box's tools menu.
5. If the server did not come installed with QElectroTech, add
   `"QET_BINARY": "C:\\Program Files\\QElectroTech\\bin\\qelectrotech.exe"`
   (your own path) to the `env` block, so the tools that start QElectroTech
   can find it — see [The program the server runs](#the-program-the-server-runs).

Only files under `QET_MCP_WORKSPACE` can be read or written (see
[Workspace confinement](#workspace-confinement)). Leave out
`QET_ENABLE_SCRIPTING` if you do not want the assistant to edit projects;
see [Scripting gate](#scripting-gate) for what that switches off.

The server's tests run on Linux. It uses nothing platform-specific, but
these steps have not yet been tested on Windows or macOS.

### With only a browser

If your web chat can run Python (on claude.ai, code execution), upload
`qet_mcp.py` together with your project and ask the assistant to run
single tools with `--call`:

```bash
python3 qet_mcp.py --call qet_elements '{"path": "drawing.qet"}'
echo '{"path": "drawing.qet"}' | python3 qet_mcp.py --call qet_conductors -
```

`--call <tool> <arguments>` runs one tool and exits. The arguments are a
JSON object, or `-` to read it from standard input, which saves quoting
JSON for a shell. The result is the tool's JSON, printed to standard
output.

| Exit code | Meaning |
|---|---|
| 0 | the tool succeeded |
| 1 | the tool reported an error (a missing file, a path outside the workspace) — the message is on standard output |
| 2 | the call itself was malformed: unknown tool, arguments that are not a JSON object — the message is on standard error |

The workspace rule applies exactly as it does in the server: with
`QET_MCP_WORKSPACE` unset, only the folder the script was started in.

The sandbox has no QElectroTech in it, so only the tools that read files
work there: `qet_project_info`, `qet_elements`, `qet_conductors`,
`qet_items`, `qet_diff`, `qet_scan`, `qet_element_info`,
`qet_element_search` and `qet_element_build`. Editing, exporting,
`qet_check` and `qet_query` need the desktop app route above.

---

## Environment variables

| Variable | Effect |
|---|---|
| `QET_MCP_WORKSPACE` | Directories tool calls may read and write, `:`-separated (`;` on Windows). Unset: the directory the server was started in. |
| `QET_MCP_ALLOW_ANY_PATH=1` | Turns the workspace check off entirely — equivalent to giving the client local filesystem access with this process's privileges. |
| `QET_MCP_CACHE_DIR` | Where the parsed index of a symbol collection is kept between runs. Default `~/.cache/qet-mcp`; with it, a new server loads a collection in well under a second instead of reading every symbol again. |
| `QET_MCP_STANDARD_SYMBOLS` | The file of your installation's standard symbols, one per device role. Default `standard-symbols.json` in QElectroTech's data folder; `qet_about` lists them. |
| `QET_MCP_INFO_FILE` | Reads `qet-assistant.json`, the file QElectroTech writes about itself and `qet_about` reports, from somewhere else than its data folder. |
| `QET_CUSTOM_ELEMENTS_DIR`, `QET_COMPANY_ELEMENTS_DIR` | The user and company symbol collections the QElectroTech the server launches uses, before the ones `qet-assistant.json` names, so a program or test that writes the parts it places keeps them in a folder of its own. |
| `QET_ENABLE_SCRIPTING=1` | Required by the tools marked * (see below); QElectroTech refuses `--run` without it, default off since [PR #984](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/984). |

### Workspace confinement

Every path in a tool call is chosen by the model. Without a policy, that
makes the server a read/write primitive for anything the OS lets the
process reach — read any project on disk, export somewhere unrelated,
overwrite a file, embed an arbitrary local image or PDF. So **data paths are
confined to `QET_MCP_WORKSPACE`**, checked at the point arguments enter the
server. A path outside it is refused with an error naming what was allowed;
symlinks are resolved first, so a link planted inside the workspace is
judged by where it points.

`binary` (the `qelectrotech` executable) and `elements_dir` (the element
collection) have their own rule, below.

#### The program the server runs

Since [PR #1129](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1129)
(merged 2026-09-29). Before it, `binary` was taken from each tool call and whatever
executable file it named was run, with the call's own paths as arguments.
Text inside a project from someone else could therefore steer an assistant
into starting another program. Now the server finds QElectroTech itself
and a call cannot choose:

| Variable | Effect |
|---|---|
| `QET_BINARY` | the QElectroTech the tools launch. Without it: the installation the server sits in (`<prefix>/share/qelectrotech/mcp/qet_mcp.py`), else `qelectrotech` on `PATH` |
| `QET_MCP_BINARIES` | other executables a call may name as `binary`, separated like `QET_MCP_WORKSPACE` — for comparing two builds |
| `QET_MCP_ALLOW_ANY_BINARY=1` | turns the check off: a call can then run any program |
| `QET_MCP_ELEMENTS` | element collections a call may name as `elements_dir`, besides the workspace and the installed one |

`binary` can be left out of every call. When given, it must be the same file
(after following symlinks) or one listed in `QET_MCP_BINARIES`; anything else
is refused, even a file inside the workspace. A setup that relied on passing
a program that is not on `PATH` needs `QET_BINARY` in its `env` block.

**Nothing is overwritten unasked.** `qet_export`, `qet_edit`,
`qet_project_new` and `qet_element_build` refuse an `output` that already
exists unless the call passes `"overwrite": true` — the one step this
server cannot undo is the one step it will not take on its own.

### Scripting gate

| | |
|---|---|
| Needs `QET_ENABLE_SCRIPTING=1` | `qet_query`, `qet_continuity`, `qet_check`, `qet_layout_check`, `qet_project_new`, `qet_edit`, and the script, live and recording tools marked so on their own pages |
| Unaffected | Everything else — they read the `.qet`/`.elmt` directly, or, for `qet_export`, use a plain CLI flag |

The variable goes in the environment the *server* is started in (the `env`
block above), and the server passes it straight through to QElectroTech —
it does not set the variable itself. A switch a program turns on for itself
is not a switch: whoever configured the server and pointed it at a
QElectroTech binary made that choice, and their own interactive
QElectroTech keeps whatever its own setting says. Without it, the tools
above return `"ok": false` with a `hint` naming the variable. Builds
from before the setting existed need nothing.

---

## Tools

| Tool | What it answers | Launches QET? |
|---|---|---|
| `qet_project_info` | Title, format version, sheets with their uuids, element/conductor counts per sheet | No |
| `qet_items` | The drawn items that are not symbols or wires — free texts, shapes, pictures, tables, symbols' text fields — each with its uuid, sheet and main fields; filter by sheet or `kind` (`text`, `shape`, `image`, `table`, `element_text`) | No |
| `qet_elements` | Placed elements: uuid, type, position, label, information bag; filter by sheet or name | No |
| `qet_conductors` | Conductors and their documentation fields (`num`, `formula`, `cable`, `bus`, `function`, `colour`, `section`); filter by attribute | No |
| `qet_diff` | **What an edit actually changed** — element moves/adds/removes/relabels, conductor field changes, sheet fields/texts/shapes/images/symbol text fields/terminal strips | No |
| `qet_scan` | Sweep a directory of projects, counting nodes carrying an attribute, with distinct values found | No |
| `qet_element_info` | Introspect a `.elmt`: translated names, terminals, dynamic-text info fields, part counts | No |
| `qet_export` | Headless export: pdf, png, svg, bom, cables, wires, wiring, nets, links, info | Yes |
| `qet_edit` | **Change a project** — place, move, rotate, label, wire, number, cross-reference, add text/shapes/images, restyle a symbol's text fields, delete, line symbols up, route wires around symbols, size a sheet for paper; returns a `qet_diff` of the result | Yes |
| `qet_query` | Read-only SQL `SELECT`/`WITH` against the project's SQLite database; omit `sql` to list queryable views/tables | Yes* |
| `qet_continuity` | ERC-style checks against the live Terminal/Conductor graph: unconnected terminals, potential mismatches, sheet-report link mismatches | Yes* |
| `qet_project_new` | Start from nothing: an empty project with a title and sheets, written and read back by QElectroTech itself | Yes* |
| `qet_element_search` | Find a symbol in a collection by name (any language), link type, kind or terminal count; results carry the `common://` path and terminal index order `qet_edit` needs | No |
| `qet_check` | Design-rule checks: duplicate labels, unlabelled masters, unnumbered conductors, empty sheets, masters missing a manufacturer reference, crowded terminals, folio reports with several wires | Yes* |
| `qet_layout_check` | **How well a drawing reads**, scored 0–100: wires that jog, extra bends, wires through symbols, overlaps, symbols off the grid, crossings, labels over wires, 4-way junctions, rows of one symbol slightly out of line, texts far from their symbol — with the moves that fix the jogs, off-grid symbols and crooked rows | Yes* |
| `qet_fluidsim_import` | Take over a FluidSIM 6 circuit (`circuit`: a `.circ`, or a folder of them, one sheet per circuit) as a new project written to `output`: every part drawn anew after ISO 1219-1 / IEC 60617, with its wires, solenoid and relay contact links, labels, values and GRAFCET charts. Returns the counts and what was not imported. The same importer as **Import FluidSIM circuit (.circ)…**, see [Importing projects](importing_projects) | Yes* |
| `qet_element_build` | Author a new `.elmt`: draw from lines/rects/ellipses/circles/arcs/polygons/text, with terminals to wire it by; computes and checks the size header | No |

\* Needs `QET_ENABLE_SCRIPTING=1`.

**Renaming a plant or a location.** `qet_edit` has two operations,
`rename_plant` (`plant`, `new_name`, `merge`, `counters`) and `rename_location`
(`plant`, `location`, `new_name`, `merge`). Every key is required. They do what
**Project → Plants and locations → Rename** does, in one undo step. `merge` says
whether `new_name` may already exist (the two then become one); `counters`
(`rename_plant` only) says which wire counters win when both plants have some:
`higher`, `new` or `old`. List the places with `qet_query` on `qet_locations`.
Added in #1986.

Three more groups of tools, merged from 2 October 2026, are described on
their own pages:

| Tools | Page | PR |
|---|---|---|
| `qet_script_api`, `qet_script_test`, `qet_script_install`, `qet_script_list`, `qet_script_read`, `qet_script_remove`, `qet_about` | [Script buttons](script_buttons#letting-an-ai-assistant-write-the-script) | [#1224](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1224) |
| `qet_live_status`, `qet_live_run_script`, `qet_live_run_stored`, `qet_live_command`, `qet_live_show_folio`, `qet_live_undo_last`, `qet_live_screenshot` | [Live mode](assistant_live_mode#what-the-assistant-can-do) | [#1225](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1225) |
| `qet_live_new_project`, `qet_live_open_project`, `qet_live_switch_project`, `qet_live_save_project`, `qet_live_close_project`, `qet_live_print`, `qet_live_changes`, `qet_live_layout_check` | [Live mode](assistant_live_mode#projects-saving-and-printing) | [#1312](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1312), [#1313](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1313) |
| `qet_recording_list`, `qet_recording_read`, `qet_recording_check`, `qet_recording_remove` | [Macro recorder](macro_recorder#turning-it-into-a-script) | [#1228](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1228) |

`qet_about` is the one to call first: it reads what QElectroTech last wrote
about itself (version, folders, whether scripting and live mode are on), and
`house_style`, your own drawing rules if you set any, which its description
tells the assistant to follow — see
[Your house style](ai_assistants#your-house-style).


---

## Worked examples

### What did that edit change?

```json
{"name": "qet_diff", "arguments": {"before": "a.qet", "after": "b.qet"}}
```

```json
"elements": { "moved_count": 4,
              "distinct_move_deltas": [[0.0, -80.0]],
              "relabelled": [], "info_changed": [] }
```

Four elements moved by one uniform delta; nothing was relabelled. That is
the answer a screenshot gave wrongly.

### Draw something, and check it landed

```json
{"name": "qet_edit", "arguments": {
  "binary": "/path/to/qelectrotech",
  "project": "in.qet", "output": "out.qet",
  "elements_dir": "/path/to/qelectrotech/elements",
  "operations": [
    {"op": "add_folio", "id": "f"},
    {"op": "set_folio_title", "folio": "$f", "title": "Starter"},
    {"op": "add_element", "id": "k1", "folio": "$f", "path": "common://.../coil.elmt", "x": 100, "y": 100},
    {"op": "add_element", "id": "k2", "folio": "$f", "path": "common://.../coil.elmt", "x": 320, "y": 100},
    {"op": "add_conductor", "folio": "$f", "from": "$k1", "from_terminal": 0, "to": "$k2", "to_terminal": 0},
    {"op": "set_conductor", "folio": "$f", "element": "$k1", "terminal": 0, "property": "num", "value": "W7"},
    {"op": "set_label", "folio": "$f", "element": "$k1", "label": "KM1"}
  ]}}
```

An op that creates something takes an `"id"`; later ops name it as `"$id"`.
Terminals are addressed by index — top to bottom, then left to right,
**not** the order the `.elmt` lists them; `qet_element_info` and
`qet_element_search` both report that index order. The result carries a
per-operation outcome *and* a `qet_diff`, because `"addConductor → true"`
says the call was accepted, not that the file came out right:

```json
"diff": {"elements":   {"before": 11, "after": 13, "added": ["{0aa3…}", "{6f63…}"]},
         "conductors": {"before": 47, "after": 48, "added": ["4:{0aa3…}/{2904…}--{6f63…}/{2904…}"],
                        "removed": []}}
```

### Straight wires: place symbols in line, then score the drawing

A wire is straight only when its two terminals are **exactly** in line; a
symbol 3 px off gives a wire with a small jog in it. Four `qet_edit`
operations line symbols up
([PR #1266](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1266)):

| Op | Arguments | Does |
|---|---|---|
| `place_element` | `folio`, `path`, `terminal`, `next_to`, `next_to_terminal`; optional `side` (`below`, `above`, `right`, `left`; default: the way `next_to_terminal` faces), `gap` (default 40 px, terminal to terminal), `angle` (a rotation applied first) | adds a symbol with its `terminal` in line with `next_to`'s terminal, and returns its uuid like `add_element`. Notes when that terminal faces the wrong way, so the wire would bend |
| `align_terminal` | `folio`, `element`, `terminal`, `to`, `to_terminal` | moves a placed symbol across, so its terminal is in line with the other one |
| `align_elements` | `folio`, `elements`, `edge` (`left`, `center`, `right`, `top`, `middle`, `bottom`); optional `to` | lines up the symbols' boxes, as *Edit > Align* does; with `to`, on that symbol |
| `distribute_elements` | `folio`, `elements`, `axis` (`horizontal`, `vertical`); optional `pitch` | spaces the symbols' origins evenly, or `pitch` apart |

`place_element` and `align_terminal` need a QElectroTech with
`qet.terminalPosition()` (development builds since 3 October 2026); with an
older one the call says which call is missing and changes nothing.

```json
{"name": "qet_edit", "arguments": {
  "project": "in.qet", "output": "out.qet", "elements_dir": "/path/to/qelectrotech/elements",
  "operations": [
    {"op": "add_element", "id": "k1", "folio": 0, "path": "common://.../coil.elmt", "x": 200, "y": 100},
    {"op": "place_element", "id": "h1", "folio": 0, "path": "common://.../lamp.elmt",
     "terminal": 0, "next_to": "$k1", "next_to_terminal": 1},
    {"op": "add_conductor", "folio": 0, "from": "$k1", "from_terminal": 1, "to": "$h1", "to_terminal": 0}
  ]}}
```

Then **`qet_layout_check`**
([PR #1265](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1265))
scores the result from 0 to 100 and lists what spoils it:

```json
{"name": "qet_layout_check", "arguments": {"project": "out.qet"}}
```

| Finding | Severity | Means |
|---|---|---|
| `avoidable_bend` | warning | two terminals face each other but are a few pixels out of line, so the wire jogs. `fixes` holds the move that makes it straight |
| `extra_bends` | info | the wire bends more often than its two ends need, often a segment moved by hand; `route_conductor` redraws it |
| `wire_through_symbol` | warning | a wire runs through a symbol it is not connected to |
| `overlapping_symbols` | warning | two symbols overlap by more than one grid step |
| `off_grid` | warning | a symbol is off the 10 px grid; `fixes` moves it on |
| `label_on_wire` | warning | a symbol's label is drawn over a wire: move the label, not the symbol |
| `four_way_junction` | warning | wires leave one point in all four directions, which reads as a crossing when printed: make it two T-junctions |
| `misaligned_branch` | info | two symbols stacked in one side branch are a little out of line, so the branch is not one straight column |
| `neighbours_out_of_line` | warning | two of the same symbol side by side (or one above the other) are out of line by less than one grid step, such as two terminals 1 px apart, so the row looks crooked; a step or more is taken as a staggered row. No wire has to join them. `fixes` holds the move that lines them up. `conflict`: neither can move (held by a straight wire, or the move would go off the grid, onto a symbol or across a wire). `after_fixes`: in line as drawn, but the moves in `fixes` would split them; does not lower the score |
| `text_far_from_symbol` | info | a text of the symbol is more than 40 px (four grid steps) from it, so it reads as belonging to something else; does not lower the score |
| `text_apart_from_label` | info | a text of the symbol is on another side of it than its label; does not lower the score. Texts in a text group are not checked, and builds older than 5 October 2026 skip both text rules |
| `crossing` | info | two wires cross; counted so two drafts can be compared, but does not lower the score |
| `crossing_at_symbol` | info | wires that leave the same symbol cross each other, as three phases do when routed one at a time in the wrong order. `fix` is one ready `route_conductors` call for the whole group (see [below](#route-a-group-of-wires-together)); a group of more than 12 wires is reported with no `fix`. Does not lower the score. Run the check again after the fix: when a crossing cannot be avoided the wires still cross |

| Argument | |
|---|---|
| `folio` | one sheet, counted from 1; leave out for all |
| `style` | `iec` (current paths are columns, wires mostly vertical), `nfpa` (ladder rungs are rows, wires mostly horizontal) or `auto` (default: decided from the drawing) |
| `max_shift` | the largest move a fix may suggest, default 40 px; a bigger jog is taken as meant |
| `limit` | how many findings to return, default 50; the summary counts them all |

The `summary` counts each finding kind, `crossings_at_symbols` among them (the
`crossing_at_symbol` findings, one per group of wires). `qet_live_layout_check`
was not checked for this rule.

The score is 60 % the share of wires with no finding and 40 % the share of
symbols with none. `fixes` is a list of `move_element` operations, one per
symbol, planned together: pass the whole list to **one** `qet_edit` call, then run the check
again. It reads only; nothing is saved.

### Route a wire around symbols

`add_conductor` takes `"route": "avoid"` to draw the new wire around the
symbols in its way, instead of QElectroTech's usual two or three straight
segments that may cross a symbol. `route_conductor` does the same to a wire
already there, named by `element` + `terminal` or by `"conductor": "{uuid}"`,
and answers `routed` or `no-route`:

```json
{"op": "add_conductor", "folio": 0, "from": "$k1", "from_terminal": 1,
 "to": "$h1", "to_terminal": 0, "route": "avoid"}
```

Where there is no way round, the wire keeps its path and the op's note says
so: not a failure. Route after placing everything; moving a symbol later
stretches the path rather than routing it again. What counts as an obstacle
is on [JavaScript Scripting](scripting#a-wires-path-segments-and-routing-around-symbols)
([PR #1245](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1245)).

### Route a group of wires together

Routed one at a time with `route_conductor`, a result can depend on which wire
goes first: three phases between two three-pole breakers can cross or run in
three clean lanes. `route_conductors` takes the uuids of the wires of **one
sheet** (from `qet_conductors`) and chooses the order itself:

```json
{"op": "route_conductors", "folio": 0,
 "conductors": ["{4f0c…}", "{7a21…}", "{b9d8…}"]}
```

| | |
|---|---|
| `folio` | the sheet, counted from 0 as for the other ops |
| `conductors` | a non-empty list of 1 to 12 wire uuids; a list of more than 12 is refused before anything runs (route the rest in another op) |

- Up to 4 wires every order is tried. From 5 to 12 wires the order given, its
  reverse and 20 fixed shuffles are tried, so the same call gives the same
  answer twice.
- Each wire is routed to avoid the symbols and the wires of the sheet outside
  the group, and the ones routed before it in that order.
- The best order is the one with the fewest crossings, then the fewest bends,
  then the shortest wire.
- The whole group is **one undo step**.
- The answer is `routed` or `no-route`. When no order can be routed, every
  wire keeps its path and the op's note says why.
- It needs `qet.routeConductorsByUuid()` in QElectroTech (see
  [JavaScript Scripting](scripting#a-wires-path-segments-and-routing-around-symbols));
  only an edit that uses it requires it.

`qet_layout_check` suggests it: its `crossing_at_symbol` finding carries the
call, ready to pass to `qet_edit`.

`route_conductor` and `route_conductors` also try again with no margin when a
symbol stands only a little in front of a terminal: where the two symbols'
boxes are 4 px or more apart the wire steps out into the gap and goes round;
under 4 px there is still no route
([#2199](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2199)).
Group routing was added in
[#2195](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2195),
the layout-check finding in
[#2197](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/2197).

### Size the sheets for a paper size

```json
{"op": "set_folio_border", "folio": 0, "property": "preset", "value": "a3-landscape"}
```

`a0`–`a5`, `letter`, `legal`, `tabloid`, `ledger`, each `-portrait` or
`-landscape`. It picks the column and row counts and sizes that fill that
sheet, allowing for the title block, as one undo step; the op's note says
what it chose and the frame's size, and `qet_export`'s PDF of it comes out
on that paper ([PR #1250](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1250)).
`set_folio_border` also sets `columns`, `column-width`, `display-columns`,
`rows`, `row-height` and `display-rows` one at a time.

### Draw a symbol that does not exist yet

```json
{"name": "qet_element_build", "arguments": {
  "output": "/path/to/collection/99_custom/my_resistor.elmt",
  "names": {"en": "Test resistor", "fr": "Résistance de test"},
  "parts": [
    {"type": "rect", "x": -10, "y": -20, "width": 20, "height": 40},
    {"type": "line", "x1": 0, "y1": -30, "x2": 0, "y2": -20},
    {"type": "line", "x1": 0, "y1": 20,  "x2": 0, "y2": 30},
    {"type": "text", "x": 14, "y": -4, "text": "R"}
  ],
  "terminals": [{"x": 0, "y": -30, "orientation": "n", "name": "1"},
                {"x": 0, "y": 30,  "orientation": "s", "name": "2"}]}}
```

Then place it with `qet_edit` like any catalogue element. Unlike a project,
a `.elmt` is not rewritten by QElectroTech on a round trip, so generating
one here is safe in a way that generating a `.qet` would not be — there is
no `toXml()` waiting to drop what this writer did not know to emit.

### Ask a question the XML cannot answer

```json
{"name": "qet_query", "arguments": {
  "binary": "/path/to/qelectrotech", "project": "industrial.qet",
  "sql": "SELECT label, COUNT(*) AS n FROM element_nomenclature_view WHERE label <> '' GROUP BY label HAVING n > 1 ORDER BY n DESC"}}
```

```json
"rows": [{"label": "V6", "n": 7}, {"label": "V5", "n": 6}, {"label": "V4", "n": 6}]
```

Duplicate element labels in a shipped example — a design-rule question,
answered by the database that already knew it. See
**[The project database](project_database)** for what `element_nomenclature_view`,
`project_summary_view` and `wiring_list_view` cover.

### How much of a corpus uses a field?

```json
{"name": "qet_scan",
 "arguments": {"directory": "examples", "tag": "conductor", "attribute": "cable"}}
```

```json
{ "files": 24, "total": 3190, "non_empty": 0, "distinct_values": [] }
```

Across the shipped examples: 3190 conductors, not one with a cable value.

---

## Notes and limits

- **`qet_export` isolates its launch.** SingleApplication keys its socket on
  `applicationFilePath()`, so a second launch of the same binary path
  forwards its request to an already-running instance and returns *that*
  process's answer, with no error. The tool copies the binary to a unique
  temporary path, gives it a private `HOME`, and runs it on the offscreen
  platform. A symlink would not work — `applicationFilePath()` resolves it
  back to the real path.
- **The CLI matches its flags exactly.** `--export-bom out.csv` is the
  supported form; `--export-bom=out.csv` is not recognised as an export at
  all, so the application starts its interface instead and a headless run
  hangs. The tool uses the positional form.
- **How `qet_diff` matches items.** Wires, sheets, free texts, shapes,
  pictures, tables and symbols' text fields are matched by their uuid when
  every item of that kind in both files has one
  ([PR #1099](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1099));
  each section of the answer says what it was matched by in `keyed_by`. A
  file saved by an older QElectroTech may lack some, and then that kind is
  matched as before: wires by the element uuid and terminal at each end,
  the other items by position. Matched by position, a moved item reads
  as one removed and one added. The file's own sheet-scoped wire ids are
  never used: they are renumbered on every save.
- **Every drawn item can be named by its uuid.** `qet_items` lists them;
  `qet_edit` takes a uuid wherever it takes a sheet (`folio`), a wire
  (`conductor`), a terminal, a table (`table`), a symbol's text field
  (`index`, looked up within the op's element) or a free text, shape or
  picture (`index`). Unlike a position, a uuid still names the same item
  after an earlier op adds or removes one
  ([PRs #1101](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1101),
  [#1108](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1108),
  [#1115](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1115),
  [#1126](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1126)).
- **`qet_edit` needs a build whose scripting API carries the drawing
  verbs.** Against an older one it reports exactly which methods are
  missing and changes nothing.
- **`elements_dir` is not optional for `common://` paths.** The sandboxed
  run has its own empty `HOME`, so QElectroTech falls back to the
  compiled-in collection path, which on a machine that never ran `make
  install` does not exist. The only symptom is `add_element` reporting that
  a file plainly present "does not resolve to an element". An absolute
  `.elmt` path works without it.
- **`set_conductor` changes the whole potential, not one segment** — that
  is what the application does, since a wire number describes a potential.
  Name a terminal carrying exactly one conductor; a terminal several
  conductors meet at names none of them and is refused.
  `set_conductor`, `move_conductor_segment` and `delete_conductor` also
  take `"conductor": "{uuid}"` (as `qet_conductors` reports it) in place of
  `element` + `terminal`, which works where two conductors meet at a
  terminal, as long as one of the conductor's two terminals carries only it.
- **A sheet's wire defaults: `set_conductor_default`.**

  Sets one of the defaults in *Sheet properties*.
  `onetextperfolio` is the option *Activate the option text by potential*:
  `"true"` draws one wire number per potential on that sheet instead of one
  per wire. Any `set_conductor` property is accepted too, as the starting
  value for wires drawn later on that sheet.

  ```json
  {"op": "set_conductor_default", "folio": 0, "property": "onetextperfolio", "value": "true"}
  ```

  `"folio": -1` sets the project's defaults instead. Sheets added
  afterwards copy them; existing sheets keep their own, so set each one.
  Like the dialogs, this has no undo.
- **A terminal can be given by its uuid**
  ([PR #1126](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1126)):
  `terminal`, `from_terminal` and `to_terminal` also take the
  terminal's uuid (as `qet_element_info` lists it) in place of its index, on
  the op's own element — for `add_conductor`, each end's own. Unlike the
  index, it tells apart two terminals at the same point. A uuid the element
  does not have stops the run, with a note naming the argument.
- **`link_elements` takes a sheet for each end**, because a master and its
  slave are normally on different sheets. Whether a pair may be linked is
  decided by QElectroTech's own `isLinkable()`, so a script cannot make a
  link the GUI would refuse.
- **An element must live inside a collection to be placeable.** An absolute
  `.elmt` path works, but only if the file sits under a directory
  QElectroTech knows as a collection — write it under the tree passed as
  `elements_dir`.
- **`qet_element_build` checks its size header against a containment
  constraint**, not a formula: the declared box runs from
  `(-hotspot_x, -hotspot_y)` to `(width - hotspot_x, height - hotspot_y)`
  and the drawing must fit inside it. A drawing that escaped its box is the
  classic way a hand-written element renders clipped in the collection
  panel while looking fine in the XML.
- **Two `qet_check` rules come from the wires-per-terminal discussion**
  ([#1158](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions/1158),
  [PR #1271](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1271)),
  both *info*: `crowded_terminals` lists terminals with more than four wires
  (two double ferrules, one each side of the screw, is already a lot; cable,
  busbar and single-line symbols carry more on purpose), and
  `reports_with_several_wires` lists folio report arrows with more than one
  wire — a style some drawings use on purpose, not an error. Pass
  `"checks": [...]` to run only some rules.
- **`qet_element_search` treats contact names as the same word in every
  form**: NO, NC, N/O, NF, and "normally open/closed". A one- or two-letter
  word such as `NC` matches only as a whole word, so "NC contact" no longer
  offers coils whose names merely contain those letters
  ([PR #1285](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1285)).
- **Each launch has its own settings, on every system.** The tools that
  start QElectroTech give it a private home folder and set
  `QET_SETTINGS_DIR`, which makes QElectroTech keep its settings in
  `<folder>/QElectroTech/QElectroTech.ini` instead of the registry (Windows),
  the system preferences (macOS) or `~/.config` (Linux). That is how
  `elements_dir` reaches QElectroTech on Windows and macOS too, and why a
  tool run never changes your own settings
  ([PRs #1183](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1183),
  [#1254](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1254)).
  You can use the same variable yourself, for example to run QElectroTech
  with a separate set of settings.
- **QElectroTech interrupts a script at 30 s** of its own accord, separate
  from the tool's own `timeout`. A very long operation list hits that
  first.
- **`qet_edit` never writes the input.** It saves to a separate file and
  diffs the two, so the original is always the thing the diff is against.

---

## Testing

```bash
python3 misc/qet-mcp/test_qet_mcp.py                      # unit + protocol, no QElectroTech needed

QET_BINARY=/path/to/qelectrotech \
QET_ELEMENTS=/path/to/qelectrotech/elements \
QET_EXAMPLES=/path/to/qelectrotech/examples \
QET_ENABLE_SCRIPTING=1 \
    python3 misc/qet-mcp/test_qet_mcp.py                  # everything, integration included
```

`QET_ENABLE_SCRIPTING=1` matters here too: without it the integration tests
that drive QElectroTech through a script all fail, and they fail as "the
edit did nothing" rather than as "scripting is off" — which reads like a
regression in the thing under test, not a missing switch.

---

## See also

- **[Connecting an AI assistant](ai_assistants)** — setup for each assistant
- **[JavaScript Scripting](scripting)** — the `qet.*` engine `qet_edit` and
  `qet_query` drive underneath
- **[Script buttons](script_buttons)**, **[Live mode](assistant_live_mode)**,
  **[Macro recorder](macro_recorder)** — the script, live and recording tools
- **[The project database](project_database)** — what `qet_query` reads
- **[CLI Reference](cli_reference)** — the export flags `qet_export` wraps
- **[Automating QElectroTech](api_reference)** — the file-format and
  headless-export ground this builds on
- [PR #969](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/969) — the server itself
- [PR #970](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/970) — the scripting-API verbs it depends on

> Checked against build `7e82f9b88` on 2026-12-19 (`route_conductors`, `crossing_at_symbol` and `crossings_at_symbols`: read from `misc/qet-mcp/qet_mcp.py` and the scripting call, which was run headless with `--run` on `examples/industrial.qet` (a group of three wires, a wire listed twice, an unknown uuid, thirteen wires); the MCP op itself and the layout check were not run through the server. `qet_live_layout_check` not read for this rule). Earlier: checked against build `7d5728e20` on 2026-12-05 (read from source, not run: `qet_fluidsim_import` and the environment variables added on 2026-12-05, from `misc/qet-mcp/qet_mcp.py` and its README). Earlier sections: checked against build `b49ce16c4` on 2026-11-27 (read from source).

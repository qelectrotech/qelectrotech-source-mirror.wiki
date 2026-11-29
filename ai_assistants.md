# Connecting an AI assistant

Let the AI assistant you already use (Claude, GitHub Copilot, Gemini,
Codex, or a model running on your own computer) open, check and edit your
QElectroTech drawings. It does this through QElectroTech's
**[MCP server](mcp_server)**, a small program that runs on your computer next
to your drawings. Nothing is uploaded to us. What the assistant reads goes to
whichever AI company runs it, as with anything else you show it.

This page is the setup for each assistant. What the tools do, and every
option, is on the [MCP server](mcp_server) page.

---

## Before you start

1. **Python 3.9 or later.** Nothing else to install: the server uses only
   Python's standard library. On Windows, get it from
   [python.org](https://www.python.org/downloads/) and tick "Add python.exe
   to PATH" in the installer. If typing `python` in a terminal opens the
   Microsoft Store, Python is not installed: that is a shortcut Windows
   ships in its place.
2. **The server itself**, one file, `qet_mcp.py`.
   * **Development builds made after 29 September 2026 install it** with
     QElectroTech: in `share/qelectrotech/mcp/` on Linux, and in the `mcp\`
     folder of the installation on Windows (installer component "AI assistant
     (MCP)", on by default). The Windows installer can also add Python for
     it: tick "Python for the AI assistant" and step 1 is done
     (`mcp\python\python.exe`).
   * **With those builds, *Help → Connect an AI assistant...*** writes the setup text below for you, with this
     installation's paths filled in: choose the assistant and the folder,
     then click Copy.
   * **With an older version**, download the file:
     [`qet_mcp.py`](https://raw.githubusercontent.com/qelectrotech/qelectrotech-source-mirror/master/misc/qet-mcp/qet_mcp.py),
     and save it anywhere, for example next to your drawings.
3. **A folder for the drawings the assistant may use.** The server only
   reads and writes inside it (`QET_MCP_WORKSPACE`). Pick a folder of
   drawings, not your whole home folder.

In every setup below, replace:

| Placeholder | With |
|---|---|
| `/path/to/qet_mcp.py` | where you saved the server |
| `/path/to/drawings` | your drawings folder |
| `/path/to/qelectrotech` | the QElectroTech program: `/usr/bin/qelectrotech` on Linux, `C:\Program Files\QElectroTech\bin\qelectrotech.exe` or wherever you installed it on Windows |

On Windows, write each `\` in a JSON file as `\\`, and use `python` where
the examples say `python3`.

### What the assistant can do

| Setting | Tools the assistant gets |
|---|---|
| nothing extra | read projects and symbols, compare two versions of a project (`qet_diff`), search the symbol collection, export to PDF/PNG/SVG/DXF and lists |
| `QET_ENABLE_SCRIPTING=1` | also **edit**: place symbols, draw wires (straight, or around other symbols), set labels, add sheets, size sheets for a paper size, check design rules, score how tidy a drawing is (`qet_layout_check`), query the project database |

Leave `QET_ENABLE_SCRIPTING` out if you only want the assistant to read.
Edits are never saved over an existing file unless the assistant asks for it
explicitly. They go to a new file you name.

> **Be careful with projects from other people.** An assistant reads the
> text in a project: labels, notes, symbol names. Text written to look like
> an instruction can steer it. Keep editing off when you work on drawings you
> did not make, and check what an assistant changed (it can show you with
> `qet_diff`).

### Telling it where QElectroTech is

With a QElectroTech built before
[PR #1129](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1129)
(September 2026), `QET_BINARY` is ignored: tell the assistant in the chat
where the QElectroTech program is when it asks.

Exports and edits start QElectroTech in the background. The server finds it
from `QET_BINARY`, else from `qelectrotech` on your `PATH`. The assistant
cannot pick another program.

---

## Setups

Each was checked as far as the "Tested" column says, on 2026-09-29.

| Assistant | Where the setup goes | Tested |
|---|---|---|
| [Claude Desktop](#claude-desktop) | Settings → Developer → Edit Config | not on Windows or macOS; same format as Claude Code |
| [Claude Code](#claude-code) | `.mcp.json` in your drawings folder, or `claude mcp add` | **a real tool call**, Claude Code 2.1.283 |
| [GitHub Copilot in VS Code](#github-copilot-in-vs-code) | `.vscode/mcp.json` | format from VS Code's documentation; not run |
| [Cursor](#cursor) | `~/.cursor/mcp.json` | format from Cursor's documentation; not run |
| [Gemini CLI](#gemini-cli) | `~/.gemini/settings.json` | **connects** (`gemini mcp list`: Connected) |
| [Codex CLI](#codex-cli) | `~/.codex/config.toml` | **setup accepted** (`codex mcp list`: enabled); no tool call |
| [LM Studio](#lm-studio) | Program → Install → Edit mcp.json | format from LM Studio's documentation; not run |

### Claude Desktop

Settings → Developer → **Edit Config**, add this, then quit the app fully
and start it again:

```json
{
  "mcpServers": {
    "qet": {
      "command": "python3",
      "args": ["/path/to/qet_mcp.py"],
      "env": {
        "QET_MCP_WORKSPACE": "/path/to/drawings",
        "QET_BINARY": "/path/to/qelectrotech",
        "QET_ENABLE_SCRIPTING": "1"
      }
    }
  }
}
```

### Claude Code

The same block, saved as `.mcp.json` in your drawings folder, or in one
command:

```bash
claude mcp add qet \
  -e QET_MCP_WORKSPACE=/path/to/drawings \
  -e QET_BINARY=/path/to/qelectrotech \
  -e QET_ENABLE_SCRIPTING=1 \
  -- python3 /path/to/qet_mcp.py
```

### GitHub Copilot in VS Code

Copilot uses tools in **agent mode** only. Save as `.vscode/mcp.json` in the
folder you open in VS Code. VS Code asks you to trust the server the first
time it starts:

```json
{
  "servers": {
    "qet": {
      "type": "stdio",
      "command": "python3",
      "args": ["/path/to/qet_mcp.py"],
      "env": {
        "QET_MCP_WORKSPACE": "/path/to/drawings",
        "QET_BINARY": "/path/to/qelectrotech",
        "QET_ENABLE_SCRIPTING": "1"
      }
    }
  }
}
```

Note the key is `servers` here, not `mcpServers`.

### Cursor

`~/.cursor/mcp.json` for every project, or `.cursor/mcp.json` in one:

```json
{
  "mcpServers": {
    "qet": {
      "type": "stdio",
      "command": "python3",
      "args": ["/path/to/qet_mcp.py"],
      "env": {
        "QET_MCP_WORKSPACE": "/path/to/drawings",
        "QET_BINARY": "/path/to/qelectrotech",
        "QET_ENABLE_SCRIPTING": "1"
      }
    }
  }
}
```

### Gemini CLI

`~/.gemini/settings.json`, or `.gemini/settings.json` in your drawings
folder:

```json
{
  "mcpServers": {
    "qet": {
      "command": "python3",
      "args": ["/path/to/qet_mcp.py"],
      "env": {
        "QET_MCP_WORKSPACE": "/path/to/drawings",
        "QET_BINARY": "/path/to/qelectrotech",
        "QET_ENABLE_SCRIPTING": "1"
      }
    }
  }
}
```

Gemini CLI starts no server in a folder you have not trusted: it asks the
first time you run `gemini` there. `gemini mcp list` should then show
`qet … Connected`.

### Codex CLI

`~/.codex/config.toml`:

```toml
[mcp_servers.qet]
command = "python3"
args = ["/path/to/qet_mcp.py"]

[mcp_servers.qet.env]
QET_MCP_WORKSPACE = "/path/to/drawings"
QET_BINARY = "/path/to/qelectrotech"
QET_ENABLE_SCRIPTING = "1"
```

`codex mcp list` should show `qet` as `enabled`.

### LM Studio

LM Studio 0.3.17 or later. In the **Program** tab of the right-hand sidebar,
**Install → Edit mcp.json**, and add the same block as
[Gemini CLI](#gemini-cli). A model running on your own computer
sends nothing anywhere, but small models use tools less reliably than the
big hosted ones. Expect more mistakes with edits.

### Any other assistant

Most take the same `command` / `args` / `env` block under `mcpServers`.
The server speaks MCP over standard input and output.

---

## Added on 29 September 2026

Four changes make this simpler. All four merged on 29 September 2026, so
they are in builds made after that (on Windows, nightlies newer than
git10275). With an older build, the setup above is the way.

### Windows: exports and edits

The exports, edits, checks and queries work on Windows, not only the
reading tools. Builds made before this change (nightlies up to git10275) could
not start QElectroTech from the server on Windows, so only the reading
tools worked there; if every export, edit, check or query fails for you,
update QElectroTech.

To run one tool from a command prompt, without an assistant, such as
`qet_layout_check` on a drawing, see `--call` on
[the MCP server page](mcp_server#with-only-a-browser). The editing and
checking tools need `QET_ENABLE_SCRIPTING=1`, as in the setup above.

### The server installed with QElectroTech

`qet_mcp.py` comes with QElectroTech (`share/qelectrotech/mcp/` on Linux,
`mcp\` in the Windows installation folder) and finds that QElectroTech and
its symbols by itself, so no download and no `QET_BINARY` are needed.

### Python with the Windows installer

The installer offers "Python for the AI assistant" (unticked by default),
so Windows users need not install Python themselves. The command becomes
`C:\Program Files\QElectroTech\mcp\python\python.exe` (in JSON, each `\` is written `\\`).

### Help → Connect an AI assistant

**Help → Connect an AI assistant...**
writes the setup for your assistant with this installation's paths filled
in:

![The dialog with Claude Desktop chosen, /home/you/drawings as the folder, editing allowed, and the setup text below](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/ai-assistant-dialog.png)

1. Pick the assistant: Claude Desktop, Claude Code, GitHub Copilot (VS
   Code), Cursor, Gemini CLI, Codex CLI or LM Studio.
2. Pick the folder of drawings it may use (*Folder it can use*).
3. Tick *Allow the assistant to edit diagrams* only if it may edit
   them. It is unticked by default.
4. **Copy**, and paste where the dialog says. The dialog writes
   nothing and starts nothing itself.

It also tells you, in bold, when something is missing:

| Message | Meaning |
|---|---|
| *The MCP server is not installed with this version* | this QElectroTech was installed without the server: use the download above |
| *Python est introuvable sur cet ordinateur* | the Python the setup names is not there. On Windows, run the QElectroTech installer again and tick *Python pour l'assistant IA*, or install Python; elsewhere, install Python 3 from your system's packages |
| *Python may not be installed* (Windows) | only the Microsoft Store shortcut answers to `python`, which opens the Store instead of running the server |

## Buttons, live mode, recordings

Merged on 2 October 2026 ([#1219](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1219)–[#1225](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1225),
[#1227](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1227), [#1228](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1228)), so in development builds made since then.
Each has its own page:

- **[Script buttons](script_buttons)**: ask the assistant for a button; it
  writes the script, tests it on a copy of a project, and stores it with an
  icon. You press it.
- **[Live mode](assistant_live_mode)**: with a setting turned on and a warning
  accepted at start, the assistant works in the project you have open, one
  Ctrl+Z per action. Since 5 October 2026 it can also create, open, save,
  close and print projects in your window, asking you before it prints.
- **[Macro recorder](macro_recorder)**: do the task once by hand while
  recording, paste the request, and the assistant writes a script it has
  checked does the same.

## If it moves your mouse, or keeps asking

### It takes over the mouse and keyboard

QElectroTech's tools never move your mouse or type for you. Even in
[live mode](assistant_live_mode), the assistant sends its commands to
QElectroTech directly, and its screenshot is one QElectroTech takes of its
own window.

If the pointer moves by itself, or the assistant tells you not to touch the
mouse for a while, it is using its own screen control (the "computer use"
some assistants have) instead of the `qet` tools. That is slower, and you
cannot work while it runs. To stop it:

1. Check that the `qet` tools are connected (see [Setups](#setups)). An
   assistant without them may try to click through the screen instead.
2. Switch the assistant's screen control off, or start the chat with
   *"Use only the qet tools; do not control the screen."*

### It keeps asking for approval

Two different things can ask:

| Who asks | What you see | To stop it |
|---|---|---|
| Your assistant | its own prompt before a tool runs, naming a `qet_…` tool | allow the `qet` tools for good, below |
| QElectroTech, in live mode only | a box titled *The assistant wants to run a script* | press **Always** in that box, or untick *Ask before running a script the assistant wrote* at the top of the *Assistant* panel. QElectroTech remembers it. |

To allow the `qet` tools in your assistant:

- **Claude Code**: in `.claude/settings.json` in your drawings folder,

  ```json
  {
    "permissions": {
      "allow": ["mcp__qet"]
    }
  }
  ```

  `mcp__qet` covers every tool of the `qet` server.
- **Gemini CLI**: add `"trust": true` to the `qet` block in
  `~/.gemini/settings.json`. Gemini then asks for none of that server's tools.
- **Other assistants**: the approval prompt usually offers an "always allow"
  choice next to "allow once". Pick it the first time each `qet` tool asks.

Once allowed, the assistant edits without asking. Edits still go to a new
file unless it asks to save over one, and in live mode each action is one
Ctrl+Z. Keep the warning in [What the assistant can do](#what-the-assistant-can-do)
in mind for projects from other people.

## Your house style

Every company draws a little differently: which way the circuit flows, how
far apart symbols sit, where tags go. Write your rules down once, in your own
words, and every assistant that connects reads them before it draws — Claude,
Copilot or any other, with no need to repeat them in each chat
([PR #1315](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1315),
merged 5 October 2026).

QElectroTech keeps the text in its own settings, the same for every project.
There is no box for it in the settings window yet: it is set by a script,
with `qet.setHouseStyle()`. Two ways:

- **Ask the assistant**, in [live mode](assistant_live_mode): *"set my house
  style to: …"*. It sends a one-line script, which the ask-first box shows you
  before it runs.
- **Run a script yourself**: save something like this as `house-style.js` and
  run it with **Project > Scripts > Run a script...**:

  ```js
  qet.setHouseStyle([
      "Grid and spacing",
      "- Never place a symbol off the 10 px grid.",
      "- Symbols on the same rail line up on one axis.",
      "Flow",
      "- Left to right, top to bottom; inputs on the left, outputs on the right.",
      "Wires",
      "- Orthogonal only. Never a 4-way junction dot: make two T-junctions.",
      "Tags",
      "- Every tag in the same place relative to its symbol, to the right."
  ].join("\n"));
  ```

  `qet.setHouseStyle("")` clears it, and `qet.log(qet.houseStyle())` shows
  what is set.

The assistant reads it with `qet_about` (as `house_style`), whose
description tells it to follow the text like any instruction you give it.
QElectroTech writes it to `qet-assistant.json` as soon as you set it from the
editor; a headless `--run` stores the setting, but the file only catches up
the next time a QElectroTech window opens. Separately, `qet_layout_check`
(and `qet_live_layout_check` in live mode) checks three rules of this kind
on its own: labels drawn over wires, 4-way junctions, and side branches out
of line.

## ChatGPT, and Claude or Copilot in a web browser

These reach a server only through the internet, from their own computers.
QElectroTech's server does not open itself to the internet, and there is no
plan to: it stays on your computer. A web chat that can run Python can
still use the server's reading tools on a project you upload to it. See
[Using it without Claude Code](mcp_server#using-it-without-claude-code).

## See also

- **[MCP server](mcp_server)**: every tool and setting
- **[JavaScript Scripting](scripting)**: what edits run underneath
- **[Script buttons](script_buttons)**, **[Live mode](assistant_live_mode)**, **[Macro recorder](macro_recorder)**: what an assistant can do with buttons, the open project and recordings

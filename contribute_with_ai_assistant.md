# Fix a bug or add a feature with an AI assistant

A step-by-step guide for someone who has never built QElectroTech (QET) and has never written C++. An AI coding assistant (such as Claude Code) does the typing; you decide what to build and check the result.

It works for any bug fix or feature. For the rules of contributing, see **[Contributing Code](contributing)**. The assistant builds QET by following **[Building from Source](building)**.

**What to expect:** the first build takes a while (about 3 minutes on a fast 24-thread machine, much longer on a laptop) and a few GB of disk. A paid plan for the AI assistant is needed.

## 1. Install the tools

You need Git, Python 3, the GitHub command-line tool (`gh`) and the assistant. The build itself needs Qt 6; the assistant installs it for you in step 3.

### Windows 10/11
1. In PowerShell as Administrator: `wsl --install`, then restart.
2. Open the **Ubuntu** app. Everything below runs inside it, not in PowerShell. QET runs as a normal Linux program there and its window opens on your desktop (Windows 11, or Windows 10 with a current WSL).
3. In Ubuntu: `sudo apt update && sudo apt install -y git curl python3`

Keep your work inside the Ubuntu home folder (`~`), not under `C:\`. Files there are much faster.

### macOS
1. In Terminal run `git --version`. If macOS offers to install developer tools, accept.
2. Install [Homebrew](https://brew.sh), then `brew install python gh`.

### Linux (Ubuntu/Debian)
```bash
sudo apt update && sudo apt install -y git curl python3
```

### Install the assistant and `gh`
```bash
curl -fsSL https://claude.ai/install.sh | bash
claude                             # sign in
```
Install `gh` from [cli.github.com](https://cli.github.com) (macOS: already done above), then run `gh auth login`. If the install command for the assistant has changed, follow the current instructions on its website.

## 2. Get your own copy of QET and the checker

On GitHub, click **Fork** on [qelectrotech-source-mirror](https://github.com/qelectrotech/qelectrotech-source-mirror). Your work goes on a branch of your fork, never straight into the main project.

Then download the checker, a small script that tests your change before you submit it (details: **[qet_verify](qet_verify)**):

```bash
mkdir -p ~/qet && cd ~/qet
git clone https://github.com/ispyisail/qet-verify
```

## 3. Start the assistant and paste the prompt

Run `claude` inside the `~/qet` folder and paste the prompt below. Replace the two lines marked `<>`.

```
I am a complete beginner. My system is <Windows with WSL / macOS / Linux>.
I want to <fix this bug / add this feature>: <link to the GitHub issue,
bugtracker entry or discussion>.

Work step by step, explain in plain language, and stop and ask me before you
delete files, install software on my computer, or post anything to GitHub.
Everything you write for GitHub (pull request, comments, replies) must follow
https://github.com/qelectrotech/qelectrotech-source-mirror/wiki/posting_with_ai_assistant
and I read it before it is posted.
The folder qet-verify next to you holds a checker; read its README.

1. Check my tools (git, python3, gh). Fix or tell me what is missing.
2. Clone my fork of qelectrotech-source-mirror into ~/qet and create a
   branch named after the change.
3. Build QET with Qt 6 by following the wiki page
   https://github.com/qelectrotech/qelectrotech-source-mirror/wiki/building
   Then run it so I can see it works.
4. BEFORE writing code, check the change is needed: search the open and
   closed issues and pull requests, and look in the source (the interface
   words differ from the code words, for example wire = conductor,
   page = folio, symbol = element). For a bug, reproduce it on the current
   code first. Tell me what you found. The feature may already exist, or
   the bug may already be fixed.
5. Show me a short plan (files to change, any new setting) and wait for my OK.
6. Implement it. Rules:
   - A change that alters existing behaviour gets an enable/disable setting
     in the settings dialog, off by default, so existing projects look the
     same.
   - New interface text is written in English inside tr().
   - Old project files must still open and look unchanged.
   - Match the style of the surrounding code. Do not reformat other code.
7. Build again and run the project's tests (ninja or
   cmake --build for all targets, then ctest --test-dir build/tests).
   Then run the checker and fix every FAIL it reports:
     ../qet-verify/verify.sh --qet-dir <my QET folder> --binary <my built qelectrotech>
   Run it again after your last commit, so the receipt names that commit.
   Try the change on a real project and show me before and after
   screenshots.
8. If the change can be seen, take a before and an after screenshot (two or
   three at most, cropped to the relevant part, from the same build with
   one thing changed). Follow the "Show what changed" section of
   https://github.com/qelectrotech/qelectrotech-source-mirror/wiki/contribute_with_ai_assistant
   Read each picture and check the caption says only what the picture shows.
   Never use one of my private projects.
9. Commit on my branch and help me open a pull request against
   qelectrotech/qelectrotech-source-mirror. Keep the description short and
   plain: what it does, how I tested it, the screenshots, and the receipt
   block that verify.sh printed (paste it exactly, never write one yourself).
```

## 4. What the checker tells you

`verify.sh` takes about a minute and prints `PASS`, `FAIL` or `SKIP` for each of three checks. It compares your change with a clean copy of the main project, so it fails only on a problem **you** added.

| Check | A FAIL means |
|---|---|
| Project and symbol files | Your change added a broken wire, a bad coordinate or another file problem in the example projects or symbols |
| Interface text is English | A new `tr()` string is not English |
| Saving a project loses nothing | Saving and reloading a project lost or invented an element, wire or terminal |

A `SKIP` is not a pass; it means that check did not run. At the end it prints a **receipt**: a short block naming the commit it checked, which goes in the pull request description. If the commit in the receipt is not the last commit of the pull request, the checks are out of date. The checker does not decide whether a feature should exist. A maintainer still decides that. More detail is in the [qet-verify README](https://github.com/ispyisail/qet-verify).

## 5. Show what changed

For a change you can see (a dialog, a menu, how a symbol or wire is drawn), a before and an after picture helps the reviewer more than a paragraph. Two or three pictures are enough.

**Rules**
- Take both pictures from the same build, with one thing changed, and say which is *before* and which is *after*.
- Crop to the part that matters.
- Read each caption against its picture. Say what is actually in the picture, nothing more.
- Use an example project or a made-up one. Never a customer's or your employer's drawing.

**Taking the pictures**

| Your setup | How | Install |
|---|---|---|
| macOS | The assistant runs the built-in `screencapture` | nothing |
| Linux | `scrot` on the real window, or run QET in a virtual display with `xvfb` so no window opens | `sudo apt install xvfb xdotool scrot` |
| Windows (WSL) | The `xvfb` route above, or take the picture yourself with the Snipping Tool and give the file to the assistant | `sudo apt install xvfb xdotool` |

If the change only affects a drawing, a sheet or an export, no screen is needed: QET writes each sheet to an image from the command line (`qelectrotech --export-png project.qet out-folder`, see the [CLI reference](cli_reference)).

**Putting them in the pull request**

GitHub has no way to upload a picture from the command line, so the assistant links to it instead:
1. Create an image-only branch in your fork (`git checkout --orphan pr-assets`) holding just the pictures. Never put pictures on the branch of the change itself.
2. Link each one as `https://raw.githubusercontent.com/<you>/<fork>/pr-assets/<file>.png`.
3. Open each link before posting. It must show the picture, not an error page.

Alternatively, drag the files into the pull request description in your web browser. GitHub hosts them for you.

## 6. Before you submit

Ask the assistant: *"Review my diff like a maintainer would. Is anything unrelated to the change included? Does behaviour stay the same when the new setting is off?"* Then read the pull request description the assistant wrote against [Posting with an AI assistant](posting_with_ai_assistant): short and plain, with the `qet-verify` receipt and any screenshots. Open the pull request only when you are happy with it.

## If you get stuck

| Problem | What to do |
|---|---|
| The build fails | Paste the last lines of the error into the assistant. A missing Qt package is the usual cause; the Building page lists them. |
| Build runs out of disk or memory | Free some space, or build with fewer parallel jobs (`cmake --build build -j2`). |
| The build seems frozen | It is probably compiling. Wait 15 minutes, then ask the assistant to show the last lines of the log. |
| Windows: files are slow | Keep everything inside the Ubuntu home folder (`~`), not under `C:\`. |
| Anything else | Paste the exact error into the assistant and ask it to explain and fix it. You can also ask on the issue you are working on. |

## See also

- [Contributing Code](contributing) — the rules and the pull request process
- [Posting with an AI assistant](posting_with_ai_assistant) — how to write the pull request and comments
- [Building from Source](building) — building by hand
- [Connecting an AI assistant](ai_assistants) — using an assistant to *use* QET rather than build it
- [qet-verify](https://github.com/ispyisail/qet-verify) — the checker used above

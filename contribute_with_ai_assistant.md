# Fix a bug or add a feature with an AI assistant

A step-by-step guide for someone who has never built QElectroTech (QET) and has never written C++. An AI coding assistant (such as Claude Code) does the typing; you decide what to build and check the result.

It works for any bug fix or feature. For the human-written rules of contributing, see **[Contributing Code](contributing)**. For building by hand without Docker, see **[Building from Source](building)**.

**What to expect:** the first build takes tens of minutes and a few GB of disk. Later builds are faster. A paid plan for the AI assistant is needed.

## 1. Install the tools

You need Git, Docker, the GitHub command-line tool (`gh`) and the assistant.

### Windows 10/11
1. In PowerShell as Administrator: `wsl --install`, then restart.
2. Install **Docker Desktop** and tick *Use the WSL 2 based engine* in Settings > General.
3. Open the **Ubuntu** app. Everything below runs inside it, not in PowerShell.
4. In Ubuntu: `sudo apt update && sudo apt install -y git curl`

Keep your work inside the Ubuntu home folder (`~`), not under `C:\`. Files there are much faster.

### macOS
1. Install **Docker Desktop** (pick the Apple Silicon or Intel download to match your Mac).
2. In Terminal run `git --version`. If macOS offers to install developer tools, accept.

### Linux (Ubuntu/Debian)
```bash
sudo apt update && sudo apt install -y git curl docker.io docker-compose-v2
sudo usermod -aG docker $USER      # then log out and back in
```

### Check Docker, then install the assistant and `gh`
```bash
docker run --rm hello-world        # should print "Hello from Docker!"
curl -fsSL https://claude.ai/install.sh | bash
claude                             # sign in
```
Install `gh` from [cli.github.com](https://cli.github.com), then run `gh auth login`. If the install command for the assistant has changed, follow the current instructions on its website.

## 2. Get the build harness and your own copy of QET

```bash
mkdir -p ~/qet && cd ~/qet
git clone https://github.com/qelectrotech/qelectrotech-docker
cd qelectrotech-docker
```

The harness downloads the QET source and builds it in a container, so you install no Qt and no compiler.

On GitHub, click **Fork** on [qelectrotech-source-mirror](https://github.com/qelectrotech/qelectrotech-source-mirror). Your work goes on a branch of your fork, never straight into the main project.

## 3. Start the assistant and paste the prompt

Run `claude` inside the `qelectrotech-docker` folder and paste the prompt below. Replace the two lines marked `<>`.

```
I am a complete beginner. My system is <Windows with WSL / macOS / Linux>.
I want to <fix this bug / add this feature>: <link to the GitHub issue,
bugtracker entry or discussion>.

This folder is a Docker harness that builds QElectroTech. Read README,
Dockerfile, docker-compose.yml and run.sh first. Work step by step, explain
in plain language, and stop and ask me before you delete files, install
software on my computer, or post anything to GitHub.

1. Check my tools (git, docker, gh). Fix or tell me what is missing.
2. Clone my fork of qelectrotech-source-mirror next to this folder and create
   a branch named after the change. Keep build output off a small system
   drive.
3. Build QET and run it so I can see it works. Docker has no screen by
   default on Windows/macOS: offer a way for me to see the window, or build
   natively if that is simpler on my system.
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
7. Test: build, run the project's tests, and try the change on a real
   project. Show me before and after screenshots.
8. Commit on my branch and help me open a pull request against
   qelectrotech/qelectrotech-source-mirror. Keep the description short and
   plain: what it does, how I tested it, the screenshots.
```

## 4. Before you submit

Ask the assistant: *"Review my diff like a maintainer would. Is anything unrelated to the change included? Does behaviour stay the same when the new setting is off?"* Then open the pull request.

## If you get stuck

| Problem | What to do |
|---|---|
| Docker says "permission denied" (Linux) | You skipped `usermod`, or did not log out and in again. |
| Build runs out of disk or memory | Docker Desktop > Settings > Resources: give it at least 8 GB RAM and 40 GB disk. |
| Build looks frozen | It is probably compiling. Wait 15 minutes, then ask the assistant to show the last lines of the log. |
| Anything else | Paste the exact error into the assistant and ask it to explain and fix it. You can also ask on the issue you are working on. |

## See also

- [Contributing Code](contributing) — the rules and the pull request process
- [Building from Source](building) — building without Docker
- [Connecting an AI assistant](ai_assistants) — using an assistant to *use* QET rather than build it

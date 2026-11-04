# Check your change with qet-verify

`qet-verify` is a small script that checks a QElectroTech change **before you open a pull request**. It takes about 15 seconds, needs only Python 3, git, an internet connection and a QElectroTech checkout, and fails only on a problem **your change adds**, not on problems already in upstream `master`.

To tell the two apart, each run downloads the current upstream `master` into your checkout and runs the same checks on the commit your branch started from. Only what your branch adds on top counts. The download goes to a private name (`refs/qet-verify/upstream-master`) and does not touch your branches.

Run it before every pull request. It catches the mistakes reviewers would otherwise send back, so you and your AI assistant spend fewer rounds (and fewer tokens) on fixes after review.

## Run it

```bash
mkdir -p ~/qet && cd ~/qet
git clone https://github.com/ispyisail/qet-verify
cd qet-verify
./verify.sh --qet-dir ~/qet/qelectrotech-source-mirror
```

Replace the `--qet-dir` path with your own checkout of QElectroTech (the folder that contains `sources/`). Commit your change first: the checks run on what is committed.

To also run the save check, add the program you built:

```bash
./verify.sh --qet-dir ~/qet/qelectrotech-source-mirror --binary ~/qet/qelectrotech-source-mirror/build/qelectrotech
```

Use a Qt 6 build. This takes about a minute.

## What it checks

| # | Check | Needs a build | A FAIL means |
|---|---|---|---|
| 1 | Project and symbol files (`tools/qet-lint`) | no | Your change added a broken wire, a bad coordinate (NaN) or another file problem in the example projects or symbols |
| 2 | Interface text (`tools/srclint`) | no | A new interface string in `tr()` is not English |
| 3 | Save check (`tools/determinism`) | yes (`--binary`) | Saving and reloading a project lost or invented an element, wire or terminal |
| 4 | `.qetdb` round trip | yes (`--binary`) | A project saved as `.qetdb` and read back is not the same as saved as `.qet` |
| 5 | `.qetdb` new data | no | Your change adds saved data to an XML writer but not to the project database (or says `qetdb: not needed (reason)` in a commit message) |
| 6 | How-to video stories (optional, `--videos`) | yes (`--binary`) | A story a [how-to video](how_to_videos) was recorded from no longer runs on your build: a menu was renamed, a dialog changed, or the result differs. Record that video again |

Each line of output is `PASS`, `FAIL` or `SKIP`, and a failure names the file that holds the details. **A `SKIP` is not a pass**: that check did not run. Without `--binary`, checks 3, 4 and 6 are skipped.

Check 6 needs [qet-how-to-video](https://github.com/ispyisail/qet-how-to-video) cloned next to `qet-verify`, and the tools listed on [Making a how-to video](how_to_videos):

```bash
cd ~/qet && git clone https://github.com/ispyisail/qet-how-to-video
cd qet-verify
./verify.sh --qet-dir ~/qet/qelectrotech-source-mirror --binary ~/qet/qelectrotech-source-mirror/build/qelectrotech \
            --videos ../qet-how-to-video/stories
```

## The receipt

At the end `verify.sh` prints a block. Paste it into your pull request description.

```
qet-verify receipt
change:    4a91ca8a1 on master (tree clean)
checks:    project files PASS | english text PASS | save check PASS
baseline:  upstream master 4a91ca8a1, branch point 4a91ca8a1 (save check: upstream master 9edfbf234)
verifier:  qet-verify f4a348e
```

`baseline` names the upstream `master` that was downloaded and the commit your branch started from, which checks 1 and 2 compared against. The save check needs a build of `master`, so it still compares with results stored in qet-verify, recorded on the `master` commit named in brackets. If the line ends with `upstream master unreachable`, the download failed (no network) and the stored results were used for every check: a FAIL may then come from `master` itself, not from your change.

`change` is the commit the checks ran on. If it is not the last commit of your pull request, or it says `UNCOMMITTED CHANGES`, the checks are out of date: run again before you paste it.

A pasted receipt shows the checks were run; it does not prove it, because anyone can type one. A maintainer may run `verify.sh` again.

## On Windows

> **Status:** all five checks passed on Windows 11 on 2026-11-05, with Git for Windows, Python 3.14 and the CI portable package. That is one run on one machine, so tell us if anything fails that should not.

Run `verify.sh` from **Git Bash** (installed with [Git for Windows](https://git-scm.com/download/win)), with Python 3.8 or newer on the `PATH`. The script finds `python`, `py -3` or `python3` by itself.

```bash
./verify.sh --qet-dir /c/src/qelectrotech-source-mirror --binary /c/build/bin/QElectroTech.exe
```

| What | On Windows |
|---|---|
| Checks 1 to 5 | All passed on Windows 11 with Git for Windows, Python 3.14 and the CI portable package |
| Checks 3 and 4 and the window | The CI package has no `qoffscreen.dll`, so these run with Qt's normal Windows platform and a window may flash briefly during each resave |
| Check 6 (how-to videos) | Skipped: the recorder needs Xvfb, openbox and xdotool |
| `--binary` | Needs the Qt DLLs next to the `.exe` (the CI portable zip has them) or on `PATH`. The script starts it with `--version` first and says so if it cannot |
| Your settings | Both save checks use their own settings folder (`QET_SETTINGS_DIR`), so they never read or change your QElectroTech settings in the registry |

A `SKIP` is not a pass. If you run it on Windows, say so in the pull request, and tell us if anything fails that should not.

## What it does not check

- Whether the feature should exist or whether the design is right. A maintainer decides that.
- QET's unit tests. Run `ctest` in your build folder yourself.
- A sanitizer build.

## With an AI assistant

Tell the assistant: *"Run qet-verify on my branch and fix every FAIL before we open the pull request. Put the receipt in the description."* The [AI assistant guide](contribute_with_ai_assistant) already points the assistant at this checker.

## See also

- [Fix a bug or add a feature with an AI assistant](contribute_with_ai_assistant)
- [Contributing Code](contributing) — the rules and the pull request process
- [Posting with an AI assistant](posting_with_ai_assistant) — how to write the pull request and comments
- [Making a how-to video](how_to_videos) — the stories check 6 replays
- [Writing wiki pages with an AI assistant](writing_wiki_pages_with_ai) — the same kind of check for wiki pages

> Checked against build `153d1c447` on 2026-11-04 (by hand: ran verify.sh with --binary and --videos on that build; all six checks passed).
>
> Windows: ran verify.sh from Git Bash with --binary on the CI portable build (run 40890077036); checks 1 to 5 passed, check 6 is skipped on Windows.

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

Each line of output is `PASS`, `FAIL` or `SKIP`, and a failure names the file that holds the details. **A `SKIP` is not a pass**: that check did not run. Without `--binary`, check 3 is skipped.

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

# Writing wiki pages with an AI assistant

Anyone can edit this wiki, and an edit is live the moment it is saved: there
is no review and no automatic check in between. That keeps the wiki open, but
it also means a page can name a menu that does not exist, describe a feature
that was never merged, or link to nothing, and every reader is misled until
someone notices. AI assistants make writing a page fast, which makes that
easier, not harder.

[qet-wiki-writer](https://github.com/ispyisail/qet-wiki-writer) gives you, and
your assistant, the rules this wiki follows and a checker to run before you
push: `wiki-lint.py`. It needs only Python 3 and git.

## Give the rules to your assistant

| Assistant | How |
|---|---|
| Claude Code | copy `skills/qet-wiki-write` from the repository into `~/.claude/skills/` (or a project's `.claude/skills/`); it loads when you ask for a wiki page |
| Any other (Copilot, ChatGPT, Gemini, …) | give it `AGENTS.md`, or keep that file in the folder it works in |

Then ask, for example: *"Write a wiki page for the feature in pull request
#1234. Check every menu name against the source, run wiki-lint.py, and do not
push until I have read it."*

The rules in short:

- **English**, with menus, dialogs and buttons named by their exact English
  label, taken from the source (`tr("…")`), not from memory.
- **One name per page.** The wiki ignores folders: `data_files/x.md` and
  `x.md` are the same page. Do not put pages in folders.
- **Every new page in `_Sidebar.md`**, with "See also" links both ways.
- **A feature in an open pull request** says so in a "Status: pending" notice
  naming the pull request, and the notice comes out when it merges.
- **A page about a feature ends with a receipt line** saying someone ran the
  steps on a real build (below).
- **Do not rewrite or revert someone else's page** because a check fails:
  tell them.

## Checking a page before you push

```bash
git clone https://github.com/ispyisail/qet-wiki-writer
W=~/qet-wiki; rm -rf $W
git clone https://github.com/qelectrotech/qelectrotech-source-mirror.wiki.git $W
# write or edit pages in $W, then:
python3 qet-wiki-writer/wiki-lint.py $W --changed --online \
        --qet-dir ~/qet/qelectrotech-source-mirror --receipt-build <commit you ran>
```

Always start from a fresh clone of the wiki: an old one misses what others
changed since.

| Option | Does |
|---|---|
| `--changed` | check only the pages you changed, so old problems on other pages do not stop you |
| `page names` | check only these pages |
| `--qet-dir` | a QElectroTech source checkout: checks menu names against it |
| `--online` | checks pending notices against GitHub (no login needed) |
| `--receipt-build` | the commit of the build you ran: a receipt naming another build fails |
| `--only a,b` | run only some checks |

| Check | Finds |
|---|---|
| `links` | a link to a page that does not exist |
| `names` | two files with the same name in different folders |
| `sidebar` | an English page not linked from `_Sidebar.md` |
| `images` | a picture missing from `images/`, or with no alt text |
| `english` | French or German sentences on an English page |
| `labels` | (warning only) a menu path like **Settings → Configure QElectroTech** whose parts are not in the source |
| `pending` | a pending notice whose pull request has already merged or closed |
| `receipt` | a feature page with no receipt line, a Draft page, or a receipt for another build |

A FAIL means fix it first; the command exits with 1. `labels` is only a
warning, because the source has variants of some names: read each one. At
the end the checker prints a short summary you can paste into the commit
message.

## The receipt line

A page that explains how a feature works ends with one line, written after
someone has run the steps on a real build:

```markdown
> Checked against build `eaeb55c` on 2026-11-04 (GUI story zoom-step, run on that build).
```

The commit is the one the build was made from. In the brackets, say how:

| In the brackets | Means |
|---|---|
| `GUI story <name>` | a [how-to video](how_to_videos) story played and checked on that build |
| `by hand` | a person followed the page's steps on that build |
| `ctest <test>` | a QElectroTech unit test covers it |
| `read from source` | only for reference tables, such as options and exit codes |

Check again when the feature changes. A page without a receipt is not wrong;
it is simply not checked yet.

### No build? Mark it as a draft

If you (or your assistant) could not run the steps, start the page with:

```markdown
> **Draft: steps not yet run on a build.**
```

Whoever later runs the steps replaces that line with the receipt. The checker
does not count a draft as checked. An assistant must not publish a draft
unless you tell it to.

## Who can run what

| You have | You can |
|---|---|
| git and Python | run the checks on links, names, sidebar, images and language |
| internet | add `--online` for the pending notices |
| the QElectroTech source | add `--qet-dir` for the menu names |
| a QElectroTech build | run the steps and write the receipt line |
| only the web editor | edit; nothing can check there, so someone with a clone checks afterwards |

## Checking the whole wiki

Nothing stops a bad edit, so run the checker over every page now and then
(without `--changed`, with `--online`). Fix your own pages; for anyone
else's, tell them or open an issue.

## See also

- [Contributing to this wiki](contributor_to_wiki_guidelines)
- [Making a how-to video](how_to_videos) — a video and its page go together
- [Check your change: qet-verify](qet_verify) — the same idea for code
- [Connecting an AI assistant](ai_assistants)
- [qet-wiki-writer on GitHub](https://github.com/ispyisail/qet-wiki-writer)

> Checked against build `153d1c447` on 2026-11-04 (by hand: ran every command on this page from a fresh clone of qet-wiki-writer, and its tests).

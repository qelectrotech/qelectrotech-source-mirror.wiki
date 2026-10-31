# Translate QElectroTech with an AI assistant

This page is for someone who wants QElectroTech's menus, dialogs and messages in their own language, or wants to finish a translation that has gaps, and would like an AI assistant to do the first draft. You need to speak the language: the AI drafts, you check, and the result goes to the project as a pull request.

There are two routes. Pick the one that matches the assistant you have:

| Your assistant | Route | What you need |
|---|---|---|
| Works on your computer and can run commands: Claude Code, GitHub Copilot in agent mode, Gemini CLI, Codex … | [Route 1](#route-1-an-assistant-that-works-on-your-computer) | Git, and the assistant does the rest, including the build |
| A chat window only: ChatGPT, claude.ai, Gemini, Le Chat … | [Route 2](#route-2-copy-and-paste-with-a-chat-assistant) | Python 3, and copy and paste |

Either way, read [What a language is made of](#what-a-language-is-made-of) first. A translation file on its own does nothing: QElectroTech has to be told the language exists. A first pull request for Latvian ([#1679](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1679)) was complete and clean, yet merging it would have changed nothing, because the file was not listed anywhere.

## What a language is made of

The English text in the source code is the original. Each translation is one file, `lang/qet_<code>.ts`, an XML file holding every English string with its translation. The build turns each `.ts` into a `.qm` file that the program loads.

**Updating a language that already exists** touches only its `.ts` file.

**Adding a new language** touches five places. The examples use Latvian, code `lv`:

| File | What to add | Why |
|---|---|---|
| `lang/qet_lv.ts` | The translation itself | |
| `cmake/qet_compilation_vars.cmake` | `${QET_DIR}/lang/qet_lv.ts` in the `TS_FILES` list, in alphabetical order | Without it the build never compiles or installs the file |
| `sources/qeticons.h` and `sources/qeticons.cpp` | `extern QIcon lv;` in the `.h`; `QIcon lv;` and `lv.addFile(":/ico/flags/lv.png");` in the `.cpp`, next to the other flags | The flag shown in the language list. Most flags are already in `ico/flags/` and in `qelectrotech.qrc`; check yours is |
| `sources/ui/configpage/generalconfigurationpage.cpp` | `ui->m_lang_cb->addItem(QET::Icons::lv, tr("Latvian"), "lv");` in `fillLang()` | Without it nobody can choose the language in **Settings → Configure QElectroTech**, tab **Languages** |
| `sources/ElementsCollection/xmlelementcollection.cpp` *(optional)* | `names.addName("lv", "<Imported elements, in Latvian>");` | The name of the "Imported elements" folder in each project |

**Do not commit the `.qm` file.** No language in the repository has one; the build makes it from the `.ts`.

## Before you start

- **Check nobody is already on it.** Search the [open pull requests](https://github.com/qelectrotech/qelectrotech-source-mirror/pulls?q=is%3Apr+is%3Aopen+translation) for your language.
- **Check whether the language already exists.** The list is in the [`lang` folder](https://github.com/qelectrotech/qelectrotech-source-mirror/tree/master/lang). If `qet_<code>.ts` is there, you are updating, not adding.
- **Start from the current source.** Strings are added every week. A translation made from an old copy misses them and is harder to merge.

## Route 1: an assistant that works on your computer

Fork [qelectrotech-source-mirror](https://github.com/qelectrotech/qelectrotech-source-mirror) on GitHub, start your assistant in an empty folder and paste the prompt below. Change the two lines marked `<>`. If you have never built QElectroTech, [Fix or add with an AI assistant](contribute_with_ai_assistant) covers installing the tools; come back here for the prompt.

```
I want QElectroTech's interface in <Latvian, code lv>. I speak it; you draft,
I review. <This is a new language / The language exists, fill its gaps>.

Stop and ask me before you delete files, install software or post anything
to GitHub. Anything you write for GitHub must follow
https://github.com/qelectrotech/qelectrotech-source-mirror/wiki/posting_with_ai_assistant

1. Clone my fork of qelectrotech-source-mirror, branch from the current
   upstream master, and name the branch translation-<code>.
2. Read https://github.com/qelectrotech/qelectrotech-source-mirror/wiki/translating_with_ai
   and follow its "What a language is made of" table. For a new language,
   create the file with Qt's lupdate so it has the right plural forms:
     lupdate sources -ts lang/qet_<code>.ts -target-language <code> -source-language en_US
   For an existing language, run the same command without -target-language
   to add the new strings.
3. Translate every string whose translation is empty or marked unfinished.
   Rules:
   - Keep every %1, %2, %n placeholder, every HTML tag and every link exactly.
   - Keep the & that marks the Alt-key letter (&File); put it on a letter
     of the translated word, unique within its menu.
   - Keep a trailing "..." or "…" on menu items that open a dialog.
   - Plural strings (numerus="yes") need one form per plural form of the
     language; lupdate created the right number of empty forms.
   - Use the electrical trade words of my country: sheet (also called folio),
     symbol (called element in the code), wire (conductor), terminal,
     title block, cross-reference. Use the same word for the same thing
     everywhere.
   - Leave names as they are: QElectroTech, Qt, file extensions, colour
     names after a colon ("White : WhiteSmoke" keeps "WhiteSmoke").
   - Leave every translation you write marked type="unfinished"; I mark
     them done when I have read them.
   Work in batches of about 150 strings and show me progress.
4. Download qet_ts_tool.py from the wiki page above and run
     python3 qet_ts_tool.py check lang/qet_<code>.ts
   Fix every problem it lists.
5. For a new language, make the code changes in the table (TS_FILES, the
   flag icon, the Settings list). Build QElectroTech, start it, switch to
   my language in Settings → Configure QElectroTech → Languages, restart it
   and show me a screenshot of the main window and of one dialog.
6. Tell me how many strings you translated and how many are left, then wait
   while I review in Qt Linguist.
7. After my review, commit only the files in the table (never the .qm) and
   help me open a pull request. The description says the draft was made
   with an AI assistant, who reviewed it, and how many strings are
   reviewed versus still marked unfinished.
```

## Route 2: copy and paste with a chat assistant

A chat assistant cannot be trusted to copy a 25 000-line XML file back without damaging it, and the file is too large for one message anyway. So the AI never sees the XML. A small script, `qet_ts_tool.py`, takes the strings that still need a translation out of the `.ts` file in numbered batches, and puts the answers back.

### 1. Get the file and the script

You need Python 3 (Windows: from [python.org](https://www.python.org/downloads/), tick *Add to PATH*).

1. Download your language's file from the [`lang` folder](https://github.com/qelectrotech/qelectrotech-source-mirror/tree/master/lang) (click the file, then the download button). For a new language, ask on the [forum](https://forum.qelectrotech.org/) or in a GitHub discussion for an empty file made with lupdate, or use Route 1. An empty file has to come from lupdate, because it sets up the plural forms.
2. Download [`qet_ts_tool.py`](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/files/qet_ts_tool.py) into the same folder.

### 2. Make the batches

```bash
python3 qet_ts_tool.py export qet_lv.ts
```

This writes `qet_lv.batch-001.json`, `qet_lv.batch-002.json` … with 150 strings each, and only the strings that have no translation yet. Use `--size 80` if your assistant cuts its answers short. Each entry looks like this:

```json
{"id": 149, "en": "%n elements will receive the “%1” numbering, in sheet and position order.", "plural_forms": 3}
```

### 3. Translate each batch

Paste this prompt into the chat once, at the start. Change `<Latvian>`:

```
You will translate the interface of QElectroTech, an electrical diagram
editor, from English into <Latvian>. I am a native speaker and will review
your work.

I will send batches as JSON. Answer each batch with JSON only: the same
list, the same "id" and "en" for each entry, plus a "tr" field with the
translation. If an entry has "plural_forms": N, "tr" is a list of N
strings, one per plural form of <Latvian>, in Qt's order. If an entry has a
"note", it explains the context; do not translate it.

Rules:
- Keep every %1, %2, %n placeholder, every HTML tag and every link exactly.
- Keep the & that marks the Alt-key letter (&File); put it on a letter of
  the translated word.
- Keep a trailing "..." or "…".
- Use the electrical trade words used in <Latvia>: sheet (also called folio),
  symbol (called element in the code), wire (conductor), terminal, title
  block, cross-reference. Use the same word for the same thing every time.
- Leave names as they are: QElectroTech, Qt, file extensions, colour names
  after a colon ("White : WhiteSmoke" keeps "WhiteSmoke").
- Do not skip entries and do not add any.

Reply "ready" and wait for the first batch.
```

Then for each batch: open the `.json` file in a text editor, copy all of it into the chat, and save the answer as `answer-001.json`, `answer-002.json` … next to the other files. If the answer is cut off, ask *"continue from id N"* and join the two parts, or export again with a smaller `--size`.

### 4. Put the answers back

```bash
python3 qet_ts_tool.py import qet_lv.ts answer-*.json
```

The script checks each answer belongs to that file (the English text must match its id) and refuses the whole import if one does not, leaving the file as it was. It also refuses an answer that is not valid JSON; ask the AI to send that batch again. Everything it imports stays marked **unfinished** until you review it.

## Review it

The AI's draft is a draft. Open the `.ts` file in **Qt Linguist** (it comes with Qt; on Ubuntu or Debian, the `linguist-qt6` package), read each string, correct it, and press **Ctrl+Enter** to mark it done.

- `lang/phrase/qet_en_<code>.qph` is a phrase book for your language. *Phrases → Open Phrase Book* in Qt Linguist shows its suggestion next to each string, which helps keep words consistent. Many entries were made by machine translation, so check them too.
- Read the menus first: they are what everybody sees.
- Strings you have not reviewed can stay unfinished. They are still built into the program, and the next translator knows which ones to look at.

## Check it before sending

```bash
python3 qet_ts_tool.py check qet_lv.ts
```

It lists every string that would show wrong in the program, and prints a count at the end:

| Problem it reports | What goes wrong in QElectroTech |
|---|---|
| placeholders differ | A number or name is missing from the message, or the wrong one is shown |
| HTML tags differ | Formatting breaks, or a line break disappears |
| link not in the English | A link points somewhere the original did not |
| lost its Alt-key letter (&) | The menu item can no longer be reached with the keyboard |
| trailing '...' added or lost | A menu item no longer shows that it opens a dialog |
| N plural forms, needs M | A count shows the wrong grammatical form |

If you have Qt installed, also run `lrelease qet_lv.ts`: it must finish without an error.

## Send it

Open a pull request with only the files from [the table](#what-a-language-is-made-of). In the description, say:

- which language, and whether it is new or an update;
- that the draft was made with an AI assistant, and who reviewed it;
- how many strings are reviewed and how many are still unfinished (the `check` command prints both);
- for a new language, a screenshot of QElectroTech in that language, if you could build it.

If you could not build QElectroTech or make the code changes for a new language, say so in the description. A maintainer can add them. Without them the language cannot be chosen, as happened with #1679.

Keep the description short: [Posting with an AI assistant](posting_with_ai_assistant).

## Common mistakes

| Mistake | Result |
|---|---|
| New `.ts` file only, no `TS_FILES` line or Settings entry | Merged, but the language never appears |
| `.qm` file committed | Asked to remove it |
| Translation made from an old copy of the source | Missing strings; merge master and run lupdate again |
| XML edited by the AI directly | Broken file, lost plural forms or entities. Route 2 avoids this |
| Everything marked finished without being read | Wrong words reach every user, and nobody knows which strings to check |
| A new empty file written by hand or by the AI | Wrong number of plural forms; create it with lupdate |

## See also

- [Languages](languages): changing the interface language, and the state of each translation
- [Fix or add with an AI assistant](contribute_with_ai_assistant): installing the tools and building QElectroTech
- [Posting with an AI assistant](posting_with_ai_assistant): writing the pull request
- [Qt Linguist manual](https://doc.qt.io/qt-6/linguist-translators.html)

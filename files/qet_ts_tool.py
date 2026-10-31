#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Help translate a QElectroTech lang/qet_<lang>.ts file with an AI chat.

  export  FILE.ts [--size N] [--all]   write the untranslated strings as numbered
                                       JSON batches: FILE.batch-001.json, ...
  import  FILE.ts ANSWER.json ...      put the AI's answers back into FILE.ts
  check   FILE.ts                      look for mistakes that break the program

The AI only ever sees and returns JSON; it never edits the .ts XML itself.
Imported strings stay marked unfinished until a person reviews them.
"""
import argparse, json, re, sys
import xml.etree.ElementTree as ET

def load(path):
    tree = ET.parse(path)
    return tree, list(tree.getroot().iter("message"))

def forms_needed(msgs):
    # lupdate writes one empty <numerusform> per plural form of the language,
    # so the most common count in the file is the right one.
    counts = [len(m.findall("translation/numerusform")) for m in msgs if m.get("numerus") == "yes"]
    return max(set(counts), key=counts.count) if counts else 2

def save(tree, path):
    ET.indent(tree, space="    ")
    with open(path, "wb") as f:
        f.write(b'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n')
        tree.write(f, encoding="utf-8", xml_declaration=False)
        f.write(b"\n")

def todo(msg):
    tr = msg.find("translation")
    return tr is not None and tr.get("type") == "unfinished"

def export(args):
    tree, msgs = load(args.file)
    n = forms_needed(msgs)
    items = []
    for i, m in enumerate(msgs):
        tr = m.find("translation")
        if tr is None or tr.get("type") in ("vanished", "obsolete"):
            continue
        if not args.all and not todo(m):
            continue
        it = {"id": i, "en": m.findtext("source")}
        if m.findtext("comment"):
            it["note"] = m.findtext("comment")
        if m.get("numerus") == "yes":
            it["plural_forms"] = n
        items.append(it)
    base = re.sub(r"\.ts$", "", args.file)
    for b in range(0, len(items), args.size):
        out = "%s.batch-%03d.json" % (base, b // args.size + 1)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(items[b:b + args.size], f, ensure_ascii=False, indent=1)
        print(out)
    print("%d strings in %d batches" % (len(items), -(-len(items) // args.size)), file=sys.stderr)

def import_(args):
    tree, msgs = load(args.file)
    done = 0
    for path in args.answers:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        text = re.sub(r"^\s*```(json)?|```\s*$", "", text.strip())   # chat code fences
        try:
            answers = json.loads(text)
        except json.JSONDecodeError as e:
            sys.exit("%s is not valid JSON (%s). Ask the AI to send the batch again." % (path, e))
        for it in answers:
            m = msgs[it["id"]]
            if m.findtext("source") != it.get("en", m.findtext("source")):
                sys.exit("id %d: source text does not match; wrong file or edited batch" % it["id"])
            tr = m.find("translation")
            t = it["tr"]
            if m.get("numerus") == "yes":
                if not isinstance(t, list):
                    sys.exit("id %d: plural string needs a list of forms" % it["id"])
                for c in list(tr):
                    tr.remove(c)
                tr.text = None
                for form in t:
                    ET.SubElement(tr, "numerusform").text = form
            else:
                tr.text = t
            tr.set("type", "unfinished")   # a person reviews it in Qt Linguist
            done += 1
    save(tree, args.file)
    print("%d strings imported, marked unfinished for review" % done)

PH = re.compile(r"%L?\d+|%n")
TAG = re.compile(r"</?[a-zA-Z][^>]*>")
URL = re.compile(r"https?://[^\s'\"<>]+")

def check(args):
    tree, msgs = load(args.file)
    n = forms_needed(msgs)
    problems = 0
    parent = {c: p for p in tree.getroot().iter("context") for c in p.iter("message")}
    for m in msgs:
        tr = m.find("translation")
        if tr is None or tr.get("type") in ("vanished", "obsolete"):
            continue
        src = m.findtext("source") or ""
        ctx = parent[m].findtext("name")
        if m.get("numerus") == "yes":
            texts = [f.text or "" for f in tr.findall("numerusform")]
            if any(texts) and len(texts) != n:
                print("%s: %d plural forms, %s needs %d\n    en: %r" % (ctx, len(texts), tree.getroot().get("language"), n, src[:100]))
                problems += 1
        else:
            texts = [tr.text or ""]
        for t in texts:
            if not t:
                continue
            why = []
            if sorted(set(PH.findall(src)) - {"%n"}) != sorted(set(PH.findall(t)) - {"%n"}):
                why.append("placeholders differ: %s vs %s" % (sorted(set(PH.findall(src))), sorted(set(PH.findall(t)))))
            if len(TAG.findall(src)) != len(TAG.findall(t)):
                why.append("HTML tags differ")
            if set(URL.findall(t)) - set(URL.findall(src)):
                why.append("link not in the English: %s" % (set(URL.findall(t)) - set(URL.findall(src))))
            if re.search(r"&[^&\s;]", src.replace("&&", "")) and not re.search(r"&[^&\s;]", t.replace("&&", "")):
                why.append("lost its Alt-key letter (&)")
            if src.endswith(("...", "…")) != t.endswith(("...", "…")):
                why.append("trailing '...' added or lost")
            for w in why:
                problems += 1
                print("%s: %s\n    en: %r\n    tr: %r" % (ctx, w, src[:100], t[:100]))
    empty = review = 0
    for m in msgs:
        if todo(m):
            tr = m.find("translation")
            if (tr.text or "").strip() or any(f.text for f in tr.findall("numerusform")):
                review += 1
            else:
                empty += 1
    print("\n%d problems · %d strings not translated · %d translated, waiting for a person to review"
          % (problems, empty, review))
    sys.exit(1 if problems else 0)

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
s = p.add_subparsers(dest="cmd", required=True)
e = s.add_parser("export"); e.add_argument("file"); e.add_argument("--size", type=int, default=150)
e.add_argument("--all", action="store_true", help="also export strings that are already translated")
e.set_defaults(f=export)
i = s.add_parser("import"); i.add_argument("file"); i.add_argument("answers", nargs="+"); i.set_defaults(f=import_)
c = s.add_parser("check"); c.add_argument("file"); c.set_defaults(f=check)
a = p.parse_args()
a.f(a)

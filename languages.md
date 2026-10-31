# Languages / Langues / Sprachen

**Choose your language / Choisissez votre langue / Wählen Sie Ihre Sprache**

---

## English 🇬🇧

Start with the English version of this wiki:

- **[Home](Home)** — Main page and navigation hub
- **[Quick Start Guide](quick_start_guide)** — Get started in 10 minutes
- **[All Pages](Home)** — View all documentation

---

## Français 🇫🇷

Commencez par la version française de ce wiki :

- **[Accueil](Home-FR)** — Page principale et hub de navigation
- **[Guide de Démarrage Rapide](quick_start_guide-FR)** — Commencez en 10 minutes
- **[Toutes les Pages](Home-FR)** — Voir toute la documentation

**Remarque:** Nous avons traduit les pages principales d'onboarding. Les autres pages sont disponibles en anglais. Nous travaillons à l'expansion des traductions françaises !

---

## Deutsch 🇩🇪

Beginnen Sie mit der deutschen Version dieses Wikis:

- **[Startseite](Home-DE)** — Hauptseite auf Deutsch
- **[Schnellstartanleitung](quick_start_guide-DE)** — Erste Schritte auf Deutsch
- **[Alle Seiten](Home-DE)** — Zur vollständigen Dokumentation

**Hinweis:** Wir haben die Hauptseiten zum Onboarding übersetzt. Weitere Seiten sind auf Englisch verfügbar. Wir arbeiten an der Erweiterung der deutschen Übersetzungen!

---

## Translation Status / État des Traductions / Übersetzungsstatus

| Page | English | Français | Deutsch |
|------|---------|----------|---------|
| Home | ✅ | ✅ | ✅ |
| Quick Start Guide | ✅ | ✅ | ✅ |
| Downloads | ✅ | ✅ | ✅ |
| FAQ | ✅ | ✅ | ✅ |
| User Manual | ✅ | ✅ | ✅ |
| Features | ✅ | ✅ | ✅ |
| Community | ✅ | ✅ | ✅ |
| Tips & Tricks | ✅ | ✅ | ✅ |
| Contributing | ✅ | ✅ | ✅ |
| Building | ✅ | ✅ | ✅ |
| API Reference | ✅ | ✅ | ✅ |
| CLI Reference | ✅ | ✅ | ✅ |
| Development Roadmap | ✅ | ✅ | ✅ |
| History | ✅ | ✅ | ✅ |
| License | ✅ | ✅ | ✅ |
| Linking elements | ✅ | ✅ | ✅ |
| Project database | ✅ | ✅ | ✅ |
| Variables & formulas | ✅ | ✅ | ✅ |
| Terminal strips | ✅ | ✅ | ✅ |
| Auto-numbering | ✅ | ✅ | ✅ |
| Title block templates | ✅ | ✅ | ✅ |
| Linking wires across pages | ✅ | ✅ | ✅ |
| Importing EPLAN parts (.edz) | ✅ | ✅ | ✅ |
| DXF import & export | ✅ | ✅ | ✅ |
| Using the element editor | ✅ | ✅ | ✅ |
| Preferences reference | ✅ | ✅ | ✅ |
| Managing collections | ✅ | ✅ | ✅ |
| Search & Replace | ✅ | ✅ | ✅ |
| Building a nomenclature query | ✅ | ✅ | ✅ |
| Conductors | ✅ | ✅ | ✅ |
| Printing and exporting | ✅ | ✅ | ✅ |
| Mouse modifiers | ✅ | ✅ | ✅ |
| Templates | ✅ | ✅ | ✅ |

**Legend:** ✅ Translated | 📋 Planned | ❌ Not yet started

---

## Help Translate / Aider à Traduire / Hilf beim Übersetzen

We want QElectroTech documentation in your language!

### How to Help

1. **[Join the Forum](https://forum.qelectrotech.org/)** — Introduce yourself
2. **Let us know** which language you can help with
3. **Contribute translations** via:
   - **Forum discussion** — Share translations there
   - **GitHub** — Open a PR with translated pages
   - **Direct message** — Contact project maintainers

### Translation Guidelines

- Keep meaning and tone consistent with English version
- Adapt examples for your region if appropriate
- Use professional but accessible language
- Test that formatting/links work correctly
- Include the language footer (`[🌐 Sélectionner la Langue](languages)`)

### Current Translators

🇫🇷 **French (Français):** Community volunteers

🇩🇪 **German (Deutsch):** Looking for volunteers!

**Want to help?** Contact us on the **[Forum](https://forum.qelectrotech.org/)**!

---

## The program's own language

This page is about the wiki. QElectroTech itself is translated separately.

### Changing it

**Settings → Configure QElectroTech → General**, tab **Languages**. The change is applied
the next time QElectroTech starts.

### "Sheet" and "folio" are the same thing

The English interface calls a page of a project a **sheet**; French, the
language QElectroTech is written in, calls it a **folio**, and many pages of
this wiki still do too. Since
[PR #1216](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1216)
(2 October 2026) every English menu, dialog and message says *sheet*, as do the
captions of the shipped title blocks. Variable names do not change with the
language: `%folio`, `%{folio-id}` and the others work as before.

Other recent fixes to the English interface: broken and machine-translated
wording ([PR #1124](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1124))
and 175 strings that still showed in French
([PR #1261](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1261)).
Options added since then can show in French until they are translated.

### Brazilian Portuguese

The Brazilian Portuguese translation (**Brazilian**, *Brazilian*, in the language list) was
updated on 30 September 2026
([PR #1189](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1189)),
from a corrected file posted on
[forum topic 3205](https://qelectrotech.org/forum/viewtopic.php?id=3205): 266
strings that had no translation now have one, and 29 were corrected.

### Translating the interface

The interface translations are the `lang/qet_<language>.ts` files in the
[source repository](https://github.com/qelectrotech/qelectrotech-source-mirror/tree/master/lang),
edited with Qt Linguist. The source text is English
([PR #1390](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1390),
8 October 2026); French is a translation like the others.

To draft a translation with an AI assistant, and for the code changes a new
language needs besides its `.ts` file, see
**[Translate QElectroTech with an AI assistant](translating_with_ai)**.

`lang/phrase/` holds a **phrase book** for each language
(`qet_en_<language>.qph`). Open yours in Qt Linguist (*Phrases → Open Phrase
Book*) and Linguist offers a suggested translation for each string as you work,
to accept or correct. Since
[PR #1006](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1006)
(24 September 2026) there is one for every language QElectroTech ships; most
suggestions in them were made by machine translation, so check each one. Phrase
books are never built into the program, so a wrong suggestion only matters if
it is accepted.

Send a finished translation as a pull request, or post the file on the
[forum](https://forum.qelectrotech.org/).

---

## Language-Specific Resources

### English Resources

- **[Main Forum](https://forum.qelectrotech.org/)**
- **[GitHub Repository](https://github.com/qelectrotech/qelectrotech-source-mirror)**
- **[Official Website](https://qelectrotech.org/)**

### French Resources / Ressources Françaises

- **[Forum Français](https://forum.qelectrotech.org/viewforum.php?id=1)** — Support en français (1,124 sujets, 7,571 messages)
- **[Site Officiel](https://qelectrotech.org/)** — Disponible partiellement en français
- **[Manuel Utilisateur](user_manual)** — À venir en français

### German Resources / Deutschsprachige Ressourcen

- **[Forum Deutsch](https://forum.qelectrotech.org/)** — Deutschsprachige Unterstützung verfügbar
- **[Offizielle Website](https://qelectrotech.org/)** — Teilweise auf Deutsch verfügbar
- **[Benutzerhandbuch](user_manual)** — Bald auf Deutsch verfügbar

---

## About Translations / À Propos des Traductions / Über Übersetzungen

### Why Multiple Languages?

QElectroTech has a global user community:
- 🇫🇷 Strong French presence (especially in Europe)
- 🇩🇪 Growing German-speaking user base
- 🌍 International contributors worldwide

Multiple languages make QET accessible to everyone!

### Quality

Translations are done by community members who understand both the language and QET. We aim for:
- **Accuracy** — Technical terms translated correctly
- **Clarity** — Easy to understand for learners
- **Consistency** — Terms used consistently throughout
- **Cultural adaptation** — Examples relevant to each region

---

## Quick Navigation

### By Language

- 🇬🇧 **English** → [Home](Home)
- 🇫🇷 **French** → [Accueil](Home-FR)
- 🇩🇪 **Deutsch** → [Startseite](Home) (Coming soon)

### Popular Pages

- **Getting Started:** [Quick Start Guide](quick_start_guide) | [Guide Rapide](quick_start_guide-FR)
- **Help:** [FAQ](faq) | [Questions Fréquentes](faq)
- **Development:** [Contributing](contributing) | [Contributing](contributing)
- **Community:** [Forum](https://forum.qelectrotech.org/)

---

## Feedback

Have suggestions for translations or want to help?

- **[Forum](https://forum.qelectrotech.org/)** — Discuss translations
- **[GitHub Issues](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Report translation issues
- **Direct message** — Contact maintainers

---

**Last Updated:** September 2026

*Translations are community-driven. Thank you to all translators!*
# Zu QElectroTech Beitragen

Vielen Dank für Ihr Interesse, zu QElectroTech beizutragen ! Dieser Leitfaden erklärt, wie Sie sich einbringen können, von Fehlermeldungen bis zum Schreiben von Code.

**Schnelllinks :**
- **[Probleme zum Arbeiten](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — 30+ Probleme benötigen Hilfe
- **[Quell-Repository](https://github.com/qelectrotech/qelectrotech-source-mirror)** — GitHub-Startseite
- **[Forum](https://forum.qelectrotech.org/)** — Gemeinschafts-Diskussion
- **[CONTRIBUTING.md](https://github.com/qelectrotech/qelectrotech-source-mirror/blob/main/CONTRIBUTING.md)** — Offizielle Richtlinien (im Repository)

## Wege zum Beitragen

### Bugs Melden

Sie haben ein Problem gefunden? Helfen Sie uns, es zu beheben:

1. **Suchen** Sie nach [vorhandenen Problemen](https://github.com/qelectrotech/qelectrotech-source-mirror/issues) um Duplikate zu vermeiden
2. **Erstellen Sie ein Problem** mit :
   - Klare Problembeschreibung
   - Schritte zum Reproduzieren
   - Erwartetes vs. tatsächliches Verhalten
   - Ihre QET-Version und Betriebssystem
   - Screenshots falls hilfreich

### Funktionen Vorschlagen

Haben Sie eine Idee ? Teilen Sie sie :

1. **Suchen** Sie nach [Diskussionen](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions) um zu sehen, ob sie bereits diskutiert wurde
2. **Öffnen Sie eine Diskussion** und erklären :
   - Was Sie tun möchten
   - Warum es nützlich wäre
   - Beliebige alternative Ansätze

### Dokumentation Schreiben

Helfen Sie, dieses Wiki und andere Dokumentationen zu verbessern :

1. Siehe **[Zum Wiki Beitragen](contributor_to_wiki_guidelines)**
2. Hilf bei der Übersetzung der Dokumentation
3. Erstellen Sie Tutorials oder Guides für häufige Workflows

### Benutzerdefinierte Elemente Erstellen

Teilen Sie Ihre Element-Bibliotheken mit der Gemeinschaft :

1. **[Erfahren Sie, wie Sie Elemente erstellen](elements_XML)**
2. Veröffentlichen Sie auf dem **[Elements-Repository](https://github.com/qelectrotech/qelectrotech-elements)**
3. Treten Sie dem Elements-Wartungs-Team bei

### Code Beitragen

Bereit zu codieren? Folgen Sie diesen Schritten :

---

## Erste Schritte mit Code-Beiträgen

### Voraussetzungen

Sie benötigen :

**Programmierfähigkeiten :**
- **C++** — QET ist in modernem C++ geschrieben (C++11 und später)
- **Qt-Framework** — Qt 5.x (aktuell stabil), Qt 6.x (aktiv in Entwicklung)
- **Git** — Versionskontrolle ; essentiell für Zusammenarbeit

**Werkzeuge und Wissen :**
- **[QET aus Quelle erstellen](building-DE)** — Das Projekt kompilieren können
- **CMake** — Von QET verwendetes Build-System
- **Verständnis von :**
  - Qt-Framework-Grundlagen (Signale/Slots, Widgets, Modelle)
  - XML-Verarbeitung (QET verwendet XML für Dateien)
  - Die **[Codebase-Struktur](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)**

**Empfohlen :**
- Gewisse Vertrautheit mit Stromlaufplänen (hilft, die Domäne zu verstehen)
- Erfahrung mit Open-Source-Beitrags-Workflows

### Schlüsseltechnologien

| Komponente | Technologie | Verwendung |
|-----------|-----------|-----|
| **GUI-Framework** | Qt 5.x / Qt 6.x | Benutzeroberfläche, plattformübergreifend |
| **Sprache** | C++ | Logik der Kern-Anwendung |
| **Build-System** | CMake | Konfiguration und Kompilierung |
| **Tests** | Catch2, googletest | Unit-Test-Framework |
| **Dokumentation** | Doxygen | API-Dokumentations-Generierung |
| **Übersetzungen** | Qt Linguist | Internationalisierung (i18n) |
| **Dateiformate** | XML | Projekte (.qet), Elemente (.elmt), Titelblöcke |
| **VCS** | Git | Versionskontrolle (GitHub) |

### Konfigurieren Sie Ihre Entwicklungsumgebung

1. **Forken** Sie das Repository auf GitHub :
   - Besuchen Sie [https://github.com/qelectrotech/qelectrotech-source-mirror](https://github.com/qelectrotech/qelectrotech-source-mirror)
   - Klicken Sie auf die Schaltfläche "Fork"
   - Erstellt Ihre eigene Kopie

2. **Klonen** Sie Ihren Fork lokal (mit Submodulen) :
   ```bash
   git clone --recursive https://github.com/IHR_BENUTZERNAME/qelectrotech-source-mirror.git
   cd qelectrotech-source-mirror
   ```

3. **Fügen Sie Remote-Upstream hinzu** um das Haupt-Repository zu verfolgen :
   ```bash
   git remote add upstream https://github.com/qelectrotech/qelectrotech-source-mirror.git
   ```

4. **Erstellen Sie einen Feature-Branch** für Ihre Arbeit :
   ```bash
   git checkout -b fix/issue-123
   # oder
   git checkout -b feature/mein-feature
   # Branch-Benennung : fix/*, feature/*, docs/*, refactor/*, etc.
   ```

5. **Konfigurieren Sie Git-Benutzer** (falls noch nicht geschehen) :
   ```bash
   git config user.name "Ihr Name"
   git config user.email "ihre.email@beispiel.com"
   ```

6. **[Aus Quelle erstellen](building-DE)** um sicherzustellen, dass die Umgebung funktioniert :
   ```bash
   mkdir build && cd build
   cmake ..
   cmake --build . --config Release
   ```

### Änderungen Anbringen

1. **Problem/Funktion verstehen :**
   - [GitHub-Problem](https://github.com/qelectrotech/qelectrotech-source-mirror/issues) gründlich lesen
   - Kommentar posten falls unklar ("Ich möchte daran arbeiten")
   - Ansatz mit Verantwortlichen für größere Änderungen besprechen

2. **Sauberen, wartbaren Code schreiben :**
   - **Code-Formatierung** befolgen : `clang-format` verwenden (Konfiguration enthalten)
   - **Eine logische Änderung pro Commit** — keine unzusammenhängenden Fixes mischen
   - **Aussagekräftige Commit-Nachrichten** — WARUM erklären, nicht nur WAS
   - **Sparsam kommentieren :** Nur komplexe Logik benötigt Kommentare
   - Funktionen konzentriert und klein halten

3. **Code-Stil-Richtlinien :**
   - **Benennung :** camelCase für Variablen/Funktionen, PascalCase für Klassen
   - **Formatierung :** Konfiguriert über `.clang-format`-Datei (vor dem Commit ausführen)
   - **Qt-Konventionen :** Qt/KDE-Kodierungsstandards befolgen
   - **Modernes C++** : C++11/14/17-Funktionen angemessen verwenden

4. **Tests für neue Funktionalität hinzufügen :**
   - Test-Framework : **Catch2** oder **googletest**
   - Unit-Tests schreiben, die Ihre Änderungen verifizieren
   - Sicherstellen, dass vorhandene Tests immer noch bestanden werden : `ctest`
   - Ausführen : `cmake --build . && ctest`

5. **Lokal erstellen und testen :**
   ```bash
   cd build
   cmake --build . --config Release
   ctest  # Tests ausführen
   ./qelectrotech  # App manuell testen
   ```

6. **Halten Sie Ihren Branch mit Upstream aktuell :**
   ```bash
   git fetch upstream
   git rebase upstream/main
   # oder zusammenführen, wenn Sie bevorzugen : git merge upstream/main
   ```

### Reichen Sie Ihren Beitrag ein

1. **Pushen** Sie Ihren Branch zu Ihrem Fork :
   ```bash
   git push origin fix/issue-123
   ```

2. **Erstellen Sie einen Pull Request (PR)** auf GitHub :
   - Gehen Sie zu Ihrem Fork → "Pull Request erstellen"-Schaltfläche
   - **Titel :** Kurz, beschreibend (z. B. "NaN-Koordinatenvalidierung beim Element-Laden beheben")
   - **Beschreibung :** Einschließen :
     - Welches Problem löst dies?
     - Wie funktioniert Ihre Lösung?
     - Screenshots für UI-Änderungen
     - Hinzugefügte Tests
     - Verwandte Probleme : "Fixes #781" oder "Closes #782"
   - **Base :** Auf den `main`-Branch setzen
   - **Draft PR :** Als Entwurf markieren, falls noch in Bearbeitung

3. **Reagieren Sie auf Feedback :**
   - Betreuer werden Ihren Code überprüfen
   - Kommentare und Vorschläge adressieren
   - Zusätzliche Commits zum gleichen Branch pushen (aktualisiert PR automatisch)
   - Seien Sie geduldig und zusammenarbeitend

4. **Halten Sie PR aktuell**, falls sich der Main-Branch ändert :
   ```bash
   git fetch upstream
   git rebase upstream/main
   git push --force-with-lease origin fix/issue-123
   ```

5. **Feiern Sie !** 🎉 Einmal genehmigt und zusammengeführt, ist Ihr Beitrag Teil von QET

---

## Code-Qualität und Normen

### Code-Formatierung

QET verwendet **clang-format** für konsistenten Code-Stil :

```bash
# Formatieren Sie Ihre Dateien vor dem Commit
clang-format -i src/meine_datei.cpp
# oder formattieren Sie alle geänderten Dateien
git diff --name-only | xargs clang-format -i
```

### Dokumentation

- **Inline-Kommentare :** Nur für nicht offensichtliche Logik
- **Funktions-Dokumentation :** Doxygen-Stil für öffentliche APIs verwenden
- **Commit-Nachrichten :** Klar, beschreibend, erklären warum nicht nur was

### Tests

- **Unit-Tests :** Tests für neue Funktionalität schreiben
- **Vorhandene Tests ausführen :** Sicherstellen, dass Sie nichts kaputt machen
- **Test-Abdeckung :** Mehr Tests = besseres Vertrauen

### Commit-Nachrichten-Richtlinien

Gute Commit-Nachrichten-Struktur :

```
Knappe Zusammenfassung in einer Zeile (50 Zeichen oder weniger)

Längere Erklärung der Änderung. Erklären Sie das Problem,
Ihre Lösung und alle Kompromisse oder Überlegungen.
Halten Sie sich an eine Linienbreite von 72 Zeichen.

Fixes #123
```

Beispiele :
- ✅ "NaN-Koordinaten-Validierung beim Element-Laden beheben"
- ✅ "Leiter-Streifen-Generator-Funktion mit Tests hinzufügen"
- ❌ "Bug beheben"
- ❌ "Code aktualisieren"

### Code-Überprüfung

- Betreuer werden Ihren Code überprüfen
- Kommentare zielen auf Verbesserung, nicht auf persönliche Kritik ab
- Seien Sie offen für Vorschläge
- Fragen Sie um Klarstellung, falls etwas unklar ist

---

## Ressourcen und Hilfe

### Wo Sie Hilfe Finden

- **[Entwickler-Dokumentation](https://de-backer.github.io/qelectrotech-source-mirror/html/pages.html)** — Architektur und API-Referenz
- **[Forum](https://forum.qelectrotech.org/)** — Fragen Sie die Gemeinschaft
- **[GitHub-Diskussionen](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions)** — Design-Anfragen und Ideen
- **[QET Erstellen](building-DE)** — Build-Anweisungen
- **[Code-Beispiele](https://github.com/qelectrotech/qelectrotech-source-mirror/tree/main/sources)** — Sehen Sie wie es implementiert ist

### Kommunikation

- **Seien Sie respektvoll** — Wir sind alle hier um QET zu verbessern
- **Seien Sie klar** — Erklären Sie, was Sie erreichen möchten
- **Fragen Sie um Hilfe** — Keine Angst vor Fragen
- **Würdigen Sie Beiträge** — Anerkennen Sie die Arbeit anderer

---

## Danke dass Sie Beitragen ! 🎉

Ihre Beiträge helfen QElectroTech ein besseres Werkzeug für alle zu werden. Sei es ein Bug-Fix, eine neue Funktion, Dokumentation oder eine Übersetzung, Ihre Arbeit wird geschätzt !

**Fragen ?** Treten Sie dem **[Forum](https://forum.qelectrotech.org/)** bei oder stellen Sie eine Frage auf **[GitHub-Diskussionen](https://github.com/qelectrotech/qelectrotech-source-mirror/discussions)**.

---

**[🌐 Sprache wählen](languages)** — English · Français · Deutsch
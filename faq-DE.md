# Häufig gestellte Fragen

Schnelle Antworten auf häufige Fragen zu QElectroTech.

## Installation und Einrichtung

### F: Wo kann ich QElectroTech herunterladen?

**A:** Besuchen Sie **[qelectrotech.org/downloads](https://qelectrotech.org/downloads/)** für:
- Windows-Installer (.exe, .msi)
- macOS-Paket (.dmg)
- Linux AppImage, Flatpak, Snap-Pakete
- Quellcode zum Kompilieren

**Oder installieren Sie über den Paketmanager:**
- **Ubuntu/Debian:** `sudo apt install qelectrotech`
- **Fedora:** `sudo dnf install qelectrotech`
- **Arch:** `sudo pacman -S qelectrotech`

### F: Was sind die Systemanforderungen?

**A:** Mindestanforderungen:
- **Windows:** Windows 7 oder später (32-Bit oder 64-Bit)
- **macOS:** macOS 10.12 oder später
- **Linux:** Qt5-kompatible Distribution (Ubuntu 18.04+, Fedora 25+, etc.)
- **RAM:** 512 MB (1 GB empfohlen)
- **Festplatte:** 100 MB für Installation

### F: Wie deinstalliere ich QElectroTech?

**A:**
- **Windows:** Systemsteuerung → Programme → Deinstallieren
- **macOS:** Ziehen Sie Anwendungen in Papierkorb, leeren
- **Linux (apt):** `sudo apt remove qelectrotech`
- **Flatpak:** `flatpak uninstall org.qelectrotech.QElectroTech`

### F: Ist QElectroTech kostenlos?

**A:** Ja! Völlig kostenlos und quelloffen:
- **Lizenz:** GNU GPL v2 (freie Software)
- **Quellcode:** Öffentlich auf GitHub verfügbar
- **Keine Kosten:** Keine Lizenzgebühren, Abos oder Einschränkungen
- **Rechtlich:** Kann für persönliche, schulische und kommerzielle Projekte verwendet werden

Siehe **[Lizenz](license)** für Details.

---

## Erste Schritte

### F: Ich habe gerade QET installiert. Wie erstelle ich mein erstes Diagramm?

**A:** Folgen Sie der **[Schnellstartanleitung](quick_start_guide-DE)** für ein Schritt-für-Schritt-Tutorial. Sie werden:
1. Ein neues Projekt erstellen
2. Elemente aus der Bibliothek hinzufügen
3. Sie mit Drähten verbinden
4. Etiketten hinzufügen
5. Ihre Arbeit speichern

Dauert etwa 10 Minuten!

### F: Wie füge ich Elemente zu meinem Diagramm hinzu?

**A:**
1. Finden Sie das **Elementenpanel** auf der rechten Seite
2. **Suchen Sie:** Geben Sie in das Suchfeld ein (z.B. "Schalter")
3. **Durchsuchen Sie:** Erweitern Sie Kategorien (Steuerung, Elektrik, etc.)
4. **Ziehen Sie:** Klicken und ziehen Sie das Element auf die Leinwand
5. **Platzieren Sie:** Lassen Sie los zum Platzieren; ziehen Sie erneut für eine weitere Kopie

**Tipps:**
- Durchsuchen Sie nach Kategorie, wenn Sie den Namen nicht kennen
- Doppelklicken Sie auf den Kategorienamen zum Erweitern
- Klicken Sie mit der rechten Maustaste auf das Element für Drehen/Spiegeln

### F: Wie verbinde ich Elemente mit Drähten?

**A:**
1. Klicken Sie auf das **Draht-Werkzeug** in der Symbolleiste (Blitz-Symbol)
2. **Klicken Sie auf einen Anschluss** (kleiner Punkt/Kreis am Element)
3. Bewegen Sie die Maus zum Anschluss des nächsten Elements
4. **Klicken Sie erneut**, um die Drahtverbindung abzuschließen
5. Der Draht wird automatisch gezeichnet

**Wichtig:** Klicken Sie nur auf Anschlüsse (Verbindungspunkte). Drähte verbinden sich nur an diesen Punkten.

### F: Wie füge ich Etiketten zu Drähten und Elementen hinzu?

**A:**
1. **Doppelklicken Sie** auf den Draht oder das Element
2. **Geben Sie Ihr Etikett ein:**
   - Draht: "L1", "Signal_A", "24V"
   - Element: "S1", "R1", "M1"
3. Drücken Sie **Eingabe**

Das Etikett erscheint jetzt auf dem Objekt.

### F: Kann ich Fehler rückgängig machen?

**A:** Ja!
- **Strg+Z** (Windows/Linux) oder **Cmd+Z** (macOS) — Rückgängig
- **Strg+Y** oder **Strg+Shift+Z** (macOS) — Wiederherstellen
- Sie können mehrfach drücken, um mehrere Schritte rückgängig zu machen

---

## Erstellen und Speichern von Diagrammen

### F: Welches Dateiformat verwendet QElectroTech?

**A:**
- **Projekte:** `.qet`-Dateien (XML-basiert, lesbar)
- **Elemente:** `.elmt`-Dateien (XML-Format für benutzerdefinierte Symbole)
- Beide sind Textdateien, in jedem Texteditor einsehbar

Siehe **[Projekt-XML-Struktur](project_XML)** und **[Element-XML-Struktur](elements_XML)** für technische Details.

### F: Kann ich QET-Dateien in anderer Software öffnen?

**A:** Teilweise:
- `.qet` und `.elmt` sind XML, daher können Texteditoren sie anzeigen/bearbeiten
- Für CAD-Software: Exportieren Sie in DXF oder SVG für Kompatibilität
- Für Dokumentation: Exportieren Sie in PDF oder PNG

Siehe **[Benutzerhandbuch → Export und Druck](user_manual)** für Optionen.

### F: Wie exportiere ich mein Diagramm?

**A:**
1. **Datei → Exportieren** (oder Rechtsklick auf Projekt/Folio)
2. Wählen Sie Format:
   - **PDF** — Am besten zum Teilen/Drucken
   - **PNG** — Bildformat für Web/Dokumente
   - **SVG** — Vektorformat, editierbar
   - **DXF** — CAD-Format
3. Wählen Sie Speicherort und Dateiname
4. Klicken Sie auf Exportieren

### F: Wie drucke ich mein Diagramm?

**A:**
1. **Datei → Drucken** (Strg+P)
2. **Konfigurieren Sie:**
   - Farbe oder Schwarzweiß
   - Seitengröße und Ausrichtung
   - Skalierung (an Seite anpassen, Originalgröße, etc.)
3. Drucken Sie auf Drucker oder PDF
4. Für mehrseitig: Richten Sie vorher das Folio-Layout ein

### F: Wie speichere ich mein Projekt?

**A:**
- **Datei → Speichern** (Strg+S) — Aktuelle Änderungen speichern
- **Datei → Speichern unter** — Mit neuem Namen speichern
- **Automatisches Speichern:** Standardmäßig aktiviert (alle paar Minuten)
- Projekte werden im `.qet`-Format gespeichert

---

## Projekte und Organisation

### F: Wie erstelle ich mehrere Diagramme in einem Projekt?

**A:**
1. **Klicken Sie mit der rechten Maustaste in das Projektpanel** (linke Seite)
2. **Neues Folio** (ein Folio = eine Seite/ein Diagramm)
3. Wählen Sie Folio-Typ (Monofilare, Multifilare, etc.)
4. Geben Sie den Titel ein
5. Neues Diagramm ready zum Bearbeiten

**Organisieren Sie:**
- Ziehen Sie Folios zum Neuordnen
- Klicken Sie mit der rechten Maustaste zum Umbenennen/Eigenschaften

### F: Wie organisiere ich ein großes Projekt?

**A:** Bewährte Verfahren:
- **Gruppieren Sie nach Funktion:** Stromversorgung, Steuerung, Sicherheit, etc.
- **Benennen Sie klar:** "Stromversorgung", "Steuerlogik", "Ausgänge", etc.
- **Verwenden Sie mehrere Folios:** Ein pro Hauptbereich
- **Einheitliche Beschriftung:** Nutzen Sie Referenzbezeichner (S1, R1, etc.)

Siehe **[Tipps und Tricks](tips_and_tricks)** für fortgeschrittene Organisationsstrategien.

### F: Kann ich Projekte mit anderen QET-Benutzern teilen?

**A:** Ja!
- **Senden Sie .qet-Dateien per E-Mail** — Tragbar, eigenständig
- **Cloud-Speicher:** Dropbox, Google Drive, etc.
- **Versionskontrolle:** Pushen Sie in Git-Repo, arbeiten Sie zusammen
- **Netzlaufwerk:** Teilen Sie über Unternehmensnetzwerk

**Hinweis:** Beide Benutzer benötigen QET zum Bearbeiten. Andere können über PDF-Export anzeigen.

---

## Elemente und Bibliotheken

### F: Wo sind alle verfügbaren Elemente?

**A:** Im **Elementenpanel** (rechte Seite):
- **Eingebaute Bibliothek:** 8.000+ Symbole enthalten
- **Suche:** Geben Sie Komponentennamen oder -nummer ein
- **Durchsuchen:** Erweitern Sie Kategorien für verschiedene Typen
- **Gemeinschaft:** Zusätzliche Elemente auf [qelectrotech.org/elements](https://qelectrotech.org/)

### F: Kann ich benutzerdefinierte Elemente erstellen?

**A:** Ja! Siehe **[Elemente erstellen](elements_XML)** für detaillierte Anweisungen zum:
- Entwerfen von Element-Grafiken
- Definieren von Verbindungsterminals
- Erstellen von Metadaten
- Verpacken zum Teilen

---

## Benötigen Sie Hilfe?

**Ressourcen:**
- **[Schnellstartanleitung](quick_start_guide-DE)** — Schnell beginnen
- **[Benutzerhandbuch](user_manual)** — Vollständige Dokumentation
- **[Tipps und Tricks](tips_and_tricks)** — Fortgeschrittene Workflows
- **[Forum](https://forum.qelectrotech.org/)** — Fragen Sie die Gemeinschaft (sehr reaktionsschnell!)
- **[GitHub-Probleme](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Melden Sie Fehler

---

**[🌐 Sprache wählen](languages)** — English · Français · Deutsch
# Downloads und Installation

Laden Sie QElectroTech auf Ihr System herunter. Wählen Sie Ihre Plattform unten für spezifische Anweisungen.

---

## Schnelllinks

- **Windows:** [Installer herunterladen](#windows)
- **macOS:** [Paket herunterladen](#macos)
- **Linux:** [Paketmanager oder AppImage](#linux)
- **Alle Downloads:** [qelectrotech.org/downloads](https://qelectrotech.org/downloads/)

---

## Systemanforderungen

### Mindestanforderungen

- **RAM:** 512 MB (1 GB empfohlen)
- **Festplattenspeicher:** 100 MB frei
- **Internet:** Für ersten Download erforderlich, optional für Offline-Nutzung

### Unterstützte Betriebssysteme

- **Windows:** Windows 7 oder später (32-Bit oder 64-Bit)
- **macOS:** macOS 10.12 oder später
- **Linux:** Ubuntu 18.04+, Fedora 25+, Debian, Arch und andere Distributionen

---

## Windows

### Option 1: Installer (Empfohlen)

**Der einfachste Weg zu beginnen.**

1. **Laden Sie** den Windows-Installer von [qelectrotech.org/downloads](https://qelectrotech.org/downloads/) herunter
   - Suchen Sie: `qelectrotech-0.100-setup.exe` oder ähnlich

2. **Führen Sie den Installer aus:**
   - Doppelklicken Sie auf die `.exe`-Datei
   - Klicken Sie im Setup-Assistenten auf "Weiter"
   - Wählen Sie den Installationsort (Standard ist ok)
   - Klicken Sie auf "Installieren"

3. **Starten Sie QElectroTech:**
   - Nach der Installation erscheint "QET starten" → klicken Sie darauf
   - Oder finden Sie im **Startmenü** → suchen Sie "QElectroTech"
   - Oder doppelklicken Sie auf die Desktop-Verknüpfung (falls erstellt)

**Erster Start:**
- Anwendung startet mit Willkommensbildschirm
- Datei → Neues Projekt zum Starten
- Siehe **[Schnellstartanleitung](quick_start_guide-DE)** für erstes Diagramm

### Option 2: Portable Version

**Keine Installation erforderlich; von USB oder Ordner ausführen.**

1. **Laden Sie** die portable ZIP von der Downloads-Seite herunter
2. **Entpacken Sie** die ZIP-Datei in einen Ordner
3. **Führen Sie** `QElectroTech.exe` direkt aus dem Ordner aus
4. Keine Registrierungsänderungen; sicher von USB auszuführen

### Option 3: Microsoft Store

**Falls in Ihrer Region verfügbar.**

1. Öffnen Sie **Microsoft Store**
2. Suchen Sie "QElectroTech"
3. Klicken Sie "Installieren"
4. Starten Sie aus dem Startmenü

---

## macOS

### Option 1: DMG-Paket (Empfohlen)

**Standard-Installationsmethode für macOS.**

1. **Laden Sie** das macOS-Paket von [qelectrotech.org/downloads](https://qelectrotech.org/downloads/) herunter
   - Suchen Sie: `qelectrotech-0.100.dmg` oder ähnlich

2. **Mounten Sie die DMG:**
   - Doppelklicken Sie auf die `.dmg`-Datei
   - Ein Fenster öffnet sich und zeigt die Anwendung

3. **Installieren Sie:**
   - Ziehen Sie das **QElectroTech**-Symbol in den **Anwendungen**-Ordner
   - (Oder doppelklicken Sie zum direkten Ausführen vom DMG)

4. **Starten Sie:**
   - Öffnen Sie den **Anwendungen**-Ordner
   - Doppelklicken Sie auf **QElectroTech**
   - (Möglicherweise wird beim ersten Start bestätigt; klicken Sie auf "Öffnen")

5. **Leichterer Zugriff:**
   - Ziehen Sie QElectroTech vom Anwendungen-Ordner zum **Dock** für schnellen Zugriff
   - Oder verwenden Sie **Launchpad**

### Option 2: Homebrew

**Falls Homebrew installiert ist.**

```bash
brew install qelectrotech
qelectrotech
```

### Option 3: AppImage

**Portable Version; keine Installation erforderlich.**

1. Laden Sie `.AppImage`-Datei von der Downloads-Seite herunter
2. Machen Sie ausführbar:
   ```bash
   chmod +x QElectroTech-*.AppImage
   ```
3. Führen Sie aus:
   ```bash
   ./QElectroTech-*.AppImage
   ```

---

## Linux

### Option 1: Paketmanager (Einfachste)

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install qelectrotech
qelectrotech
```

**Fedora/RHEL:**
```bash
sudo dnf install qelectrotech
qelectrotech
```

**Arch Linux:**
```bash
sudo pacman -S qelectrotech
qelectrotech
```

**Andere Distributionen:**
- Suchen Sie "qelectrotech" in Ihrem Paketmanager
- Oder verwenden Sie Flatpak/Snap (unten)

### Option 2: Flatpak

**Universelles Linux-Paket; funktioniert auf den meisten Distributionen.**

1. **Installieren Sie Flatpak** (falls noch nicht installiert):
   ```bash
   # Ubuntu/Debian
   sudo apt install flatpak
   
   # Fedora
   sudo dnf install flatpak
   ```

2. **Installieren Sie QElectroTech:**
   ```bash
   flatpak install org.qelectrotech.QElectroTech
   ```

3. **Führen Sie aus:**
   ```bash
   flatpak run org.qelectrotech.QElectroTech
   ```

### Option 3: Snap

**Falls Snap installiert ist:**

```bash
sudo snap install qelectrotech
qelectrotech
```

### Option 4: AppImage

**Keine Installation erforderlich; tragbar.**

1. **Laden Sie** `.AppImage` von [qelectrotech.org/downloads](https://qelectrotech.org/downloads/) herunter
2. **Machen Sie ausführbar:**
   ```bash
   chmod +x QElectroTech-*.AppImage
   ```
3. **Führen Sie aus:**
   ```bash
   ./QElectroTech-*.AppImage
   ```

### Option 5: Aus Quelle kompilieren

**Für Entwickler oder falls kein Paket verfügbar ist:**

Siehe **[QET erstellen](building)** für detaillierte Kompilierungsanweisungen.

---

## Erster Start: Erste Schritte

### Nach der Installation

1. **Starten Sie QElectroTech**
   - Windows: Startmenü → QElectroTech
   - macOS: Anwendungen → QElectroTech
   - Linux: Anwendungsmenü oder `qelectrotech` Befehl

2. **Anfangsbildschirm erscheint:**
   - Willkommensdialog oder leeres Fenster
   - Bereit für Ihr erstes Projekt

3. **Erstellen Sie Ihr erstes Projekt:**
   - **Datei → Neues Projekt**
   - Wählen Sie Seitengröße (A4 ist ok)
   - Klicken Sie auf **OK**
   - Leeres Diagramm erscheint

4. **Beginnen Sie zu zeichnen:**
   - Elementenpanel auf der rechten Seite: Suchen Sie "Schalter"
   - Ziehen Sie Element auf die Leinwand
   - Fügen Sie weitere Elemente hinzu
   - Zeichnen Sie Drähte zum Verbinden
   - Doppelklicken Sie, um Etiketten hinzuzufügen

5. **Speichern Sie Ihre Arbeit:**
   - **Datei → Speichern** (Strg+S)
   - Wählen Sie Speicherort und Dateiname
   - Gespeichert im `.qet`-Format

### Nächste Schritte

- **[Schnellstartanleitung](quick_start_guide-DE)** — 10-Minuten-Tutorial
- **[Benutzerhandbuch](user_manual)** — Vollständige Funktionsreferenz
- **[Häufig gestellte Fragen](faq-DE)** — Häufige Fragen
- **[Forum](https://forum.qelectrotech.org/)** — Fragen Sie die Gemeinschaft

---

## Fehlerbehebung

### "Anwendung startet nicht"

**Windows:**
- Versuchen Sie, als Administrator auszuführen
- Stellen Sie sicher, dass .NET Framework installiert ist
- Überprüfen Sie Windows-Updates

**macOS:**
- Bestätigen Sie "Öffnen" beim ersten Start
- Überprüfen Sie, dass die App vollständig heruntergeladen wurde
- Versuchen Sie, Papierkorb zu leeren und neu zu installieren

**Linux:**
- Stellen Sie sicher, dass alle Abhängigkeiten installiert sind: `sudo apt install libqt5gui5 libqt5svg5`
- Versuchen Sie: `qelectrotech --version` zur Überprüfung
- Überprüfen Sie Dateiberechtigungen

### "Abhängigkeiten fehlen"

**Ubuntu/Debian:**
```bash
sudo apt install libqt5gui5 libqt5svg5 qt5-image-formats-plugins
```

**Fedora:**
```bash
sudo dnf install qt5-qtbase qt5-qtsvg
```

### "Langsam oder verzögert"

- Stellen Sie sicher, dass 1GB+ RAM verfügbar ist
- Schließen Sie andere Anwendungen
- Deaktivieren Sie visuelle Effekte wenn nötig
- Aktualisieren Sie Grafiktreiber

### "Kann Dateien nicht speichern"

- Stellen Sie sicher, dass Sie Schreibberechtigungen im Ordner haben
- Versuchen Sie, im Dokumentenordner zu speichern
- Überprüfen Sie verfügbaren Festplattenspeicher

### Weitere Hilfe?

- **[Häufig gestellte Fragen](faq-DE)** — Häufige Fragen
- **[Forum](https://forum.qelectrotech.org/)** — Fragen Sie die Gemeinschaft
- **[GitHub-Probleme](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Fehler melden

---

## QElectroTech auf dem neuesten Stand halten

### Auf Updates prüfen

**Windows/macOS:**
- **Hilfe → Nach Updates suchen** (falls verfügbar)
- Oder laden Sie die neueste Version von der Website herunter

**Linux:**
- Paketmanager verwaltet Updates automatisch
- Oder: `sudo apt upgrade qelectrotech`

### Auf neueste Version aktualisieren

**Windows:**
- Laden Sie den neuesten Installer herunter und führen Sie ihn aus

**macOS:**
- Laden Sie das neueste DMG herunter und ersetzen Sie die Anwendung

**Linux (apt):**
```bash
sudo apt update
sudo apt upgrade qelectrotech
```

**Flatpak:**
```bash
flatpak update org.qelectrotech.QElectroTech
```

**Snap:**
```bash
sudo snap refresh qelectrotech
```

---

## Tragbar vs. Installiert

### Wann tragbar verwenden

- ✅ Von USB-Laufwerk ausführen
- ✅ Keine Administratorrechte auf dem Computer
- ✅ Vorübergehende Installation
- ✅ Vor vollständiger Installation testen
- ✅ Mehrere Versionen

### Wann Installieren verwenden

- ✅ Dauerhafte Installation
- ✅ Startmenü-Verknüpfungen gewünscht
- ✅ Systemintegration
- ✅ Einfachere Updates
- ✅ Normale Verwendung

---

## QElectroTech deinstallieren

### Windows

- **Systemsteuerung** → **Programme** → **Programm deinstallieren**
- Suchen Sie QElectroTech → Klicken Sie **Deinstallieren**
- Folgen Sie den Anweisungen

### macOS

- Öffnen Sie den **Anwendungen**-Ordner
- Ziehen Sie **QElectroTech** in den **Papierkorb**
- Papierkorb leeren
- Optional: Einstellungen löschen:
  ```bash
  rm -rf ~/.config/qelectrotech
  ```

### Linux (apt)

```bash
sudo apt remove qelectrotech
sudo apt autoremove  # Optional: Abhängigkeiten entfernen
```

### Flatpak

```bash
flatpak uninstall org.qelectrotech.QElectroTech
```

### Snap

```bash
sudo snap remove qelectrotech
```

---

## Benötigen Sie Hilfe?

- **[Schnellstartanleitung](quick_start_guide-DE)** — Schnell starten
- **[Häufig gestellte Fragen](faq-DE)** — Häufige Installationsfragen
- **[Forum](https://forum.qelectrotech.org/)** — Fragen Sie die Gemeinschaft
- **[Gemeinschaft](community)** — Supportkanäle finden

---

## Jetzt herunterladen

**Bereit zum Start?**

→ **[QElectroTech herunterladen](https://qelectrotech.org/downloads/)**

Oder wählen Sie oben Ihre Plattform für detaillierte Anweisungen!

---

**[🌐 Sprache wählen](languages)** — English · Français · Deutsch
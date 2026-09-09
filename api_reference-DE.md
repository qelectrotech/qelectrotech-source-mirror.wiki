# API-Referenz

Erweitern und automatisieren Sie QElectroTech durch Scripting, Plugins und XML-Manipulation.

---

## Überblick

QElectroTech bietet mehrere Möglichkeiten zur Funktionserweiterung und Workflow-Automatisierung:

1. **Scripting** — Python-Skripte zur Automatisierung
2. **Plugins** — Mit benutzerdefinierten Funktionen erweitern (Python, etc.)
3. **XML-Manipulation** — Direkte Dateienbearbeitung für benutzerdefinierte Tools
4. **Doxygen-API** — C++-API für Entwickler, die Erweiterungen erstellen

---

## Erste Schritte

### Für Wen Dieser Leitfaden

- **Entwickler** die QET erweitern möchten
- **Power-Benutzer** die Workflows automatisieren
- **Tool-Builder** die benutzerdefinierte Dienstprogramme erstellen
- **Forscher** die QET-Dateien programmatisch verarbeiten

### Voraussetzungen

- Grundlegende Programmierkenntnisse (Python empfohlen)
- Verständnis von QET-Dateiformaten (XML)
- Vertrautheit mit QET-Benutzeroberfläche und Terminologie

---

## Scripting

### Python-Scripting

QElectroTech unterstützt **Python-Scripting** für Automatisierungsaufgaben.

#### Verfügbare Anwendungsfälle

- **Leiter-Block-Generierung** — Automatisches Erstellen von Terminalleisten
- **Auto-Nummerierung** — Elemente und Leiter programmatisch nummerieren
- **Batch-Operationen** — Mehrere Diagramme verarbeiten
- **Datenexport** — Informationen aus Projekten extrahieren
- **Benutzerdefinierte Berichte** — Spezialisierte Dokumentation generieren

#### Terminal-Block-Generator (Beispiel)

Der **Terminal-Block-Generator** ist ein von der Gemeinschaft beigestütztes Python-Plugin, das die Erstellung von Terminalleisten automatisiert.

**Funktionen:**
- Generieren Sie Terminal-Blöcke aus Leiter-Listen
- Passen Sie die Terminal-Nummerierung an
- Exportieren Sie Terminal-Dokumentation

**Gemeinschaft:**
- 55 Themen, 895 Beiträge im Forum
- Aktive Entwicklung und Unterstützung
- Verfügbar auf GitHub

**Erste Schritte:**
- Forum: https://qelectrotech.org/forum/viewforum.php?id=14
- Python-Plugin-Beispiel für QET

### Ihre Eigenen Skripte Schreiben

#### Script-Struktur

QET-Skripte typischerweise:

1. **Lesen** Sie Projekt-/Element-Dateien (XML)
2. **Verarbeiten** Sie die Daten (Python-Logik)
3. **Schreiben** Sie in Datei oder generieren Sie Ausgabe

#### Beispiel-Workflow

```python
# Pseudo-Code-Beispiel
import xml.etree.ElementTree as ET

# QET-Projekt lesen
project = ET.parse('meinprojekt.qet')
root = project.getroot()

# Alle Elemente suchen
for element in root.findall('.//element'):
    # Element verarbeiten
    ref = element.get('id')
    print(f"Verarbeite Element: {ref}")

# Zurück schreiben
project.write('meinprojekt_modifiziert.qet')
```

#### Häufige Aufgaben

**Element-Daten Lesen:**
- `.elmt` XML-Dateien analysieren
- Anschlüsse, Grafiken, Eigenschaften extrahieren
- Auf Element-Bibliotheken zugreifen

**Projekte Ändern:**
- Elemente hinzufügen/entfernen
- Leiter-Eigenschaften ändern
- Nummerierung aktualisieren

**Berichte Generieren:**
- Element-Listen extrahieren
- Nomenclature generieren
- Verdrahtungsdiagramme erstellen

### Benötigte Python-Bibliotheken

```bash
# XML-Verarbeitung (in Python integriert)
import xml.etree.ElementTree as ET

# Für fortgeschrittene Aufgaben
pip install lxml  # Bessere XML-Unterstützung
```

### Forum-Diskussion

**Script-Forum:** https://qelectrotech.org/forum/viewforum.php?id=14

Themen umfassen:
- Auto-Nummerungs-Skripte
- Schrank-Layout-Generatoren
- Datenextraktions-Tools
- Batch-Verarbeitungs-Beispiele

---

## Plugins

### Plugin-System

QElectroTech unterstützt **Plugins** für tiefe Integration.

#### Verfügbare Plugins

**Terminal-Block-Generator**
- Typ: Python-Plugin
- Zweck: Automatisieren Sie die Erstellung von Terminalleisten
- Gemeinschafts-Support: Ja
- Forum: Terminal-Block-Generator-Forum (55 Themen)

#### Plugin-Entwicklung

**Erstellen Sie ein Plugin:**

1. **Verstehen Sie die Plugin-Schnittstelle** — Wie QET Ihren Code aufruft
2. **Schreiben Sie Plugin-Code** — Python oder C++ je nach Integration
3. **Verpacken Sie das Plugin** — Legen Sie es im QET-Plugin-Verzeichnis ab
4. **Testen Sie gründlich** — Gewährleisten Sie Stabilität
5. **Teilen Sie mit der Gemeinschaft** — Tragen Sie zum Forum bei

**Plugin-Verzeichnisse:**

**Linux:**
```
~/.local/share/QElectroTech/plugins/
```

**Windows:**
```
%APPDATA%\QElectroTech\plugins\
```

**macOS:**
```
~/Library/Application Support/QElectroTech/plugins/
```

#### Plugin-Beispiele

**Terminal-Block-Generator:**
- Generiert Terminal-Leisten programmatisch
- Verarbeitet Leiter-Listen
- Erstellt Nomenclature

**Mögliche Plugin-Ideen:**
- Benutzerdefinierte Element-Bibliotheks-Manager
- Report-Generatoren
- Import/Export-Übersetzer
- Design-Regel-Checker
- Materialkosten-Tools

### Forum-Diskussionen

**Code/Programmierung-Forum:** https://qelectrotech.org/forum/viewforum.php?id=17 (91 Themen, 1.231 Beiträge)

**Script-Forum:** https://qelectrotech.org/forum/viewforum.php?id=14 (33 Themen, 374 Beiträge)

---

## XML-Manipulation

### Projekt-Dateiformat (.qet)

QET-Projekte werden im XML-Format gespeichert. Grundstruktur:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project>
  <properties>
    <author>Name</author>
    <date>2026-01-01</date>
    <title>Mein Projekt</title>
  </properties>
  <diagrams>
    <diagram name="Schema 1">
      <elements>
        <element name="S1" type="..." x="10" y="20">
          <!-- Element-Daten -->
        </element>
      </elements>
      <conductors>
        <conductor num="1">
          <!-- Leiter-Daten -->
        </conductor>
      </conductors>
    </diagram>
  </diagrams>
</project>
```

### Element-Dateiformat (.elmt)

Benutzerdefinierte Elemente verwenden das XML-Format:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<definition version="0.100">
  <uuid uuid="..."/>
  <names>
    <name lang="en">Mein Element</name>
    <name lang="de">Mein Element</name>
  </names>
  <informations>...</informations>
  <description>Element-Beschreibung</description>
  <graphic>
    <!-- Grafikelemente -->
  </graphic>
  <terminals>
    <!-- Anschluss-Definitionen -->
  </terminals>
</definition>
```

### Dateien Bearbeiten

Sie können XML-Dateien direkt ändern:

1. **Extrahieren** Sie `.qet`-Datei (Umbenennung in `.zip`)
2. **Bearbeiten** Sie XML-Dateien darin
3. **Komprimieren** Sie und benennen Sie in `.qet` um
4. **Öffnen** Sie in QET

### XML in Python Analysieren

```python
import xml.etree.ElementTree as ET

# Projekt laden
tree = ET.parse('meinprojekt.qet')
root = tree.getroot()

# Elemente durchlaufen
for elem in root.findall('.//element'):
    name = elem.get('name')
    elem_type = elem.get('type')
    print(f"Element: {name}, Typ: {elem_type}")

# Änderungen speichern
tree.write('meinprojekt_modifiziert.qet', encoding='UTF-8')
```

---

## Zusätzliche Ressourcen

- **[QET Erstellen](building-DE)** — Aus Quelle kompilieren
- **[Zu QET Beitragen](contributing-DE)** — Code-Beitrag-Anleitung
- **[Doxygen-API](https://download.qelectrotech.org/qet/doxygen/html/)** — C++-API-Referenz
- **[Script-Forum](https://qelectrotech.org/forum/viewforum.php?id=14)** — Diskutieren und Teilen
- **[Code-Forum](https://qelectrotech.org/forum/viewforum.php?id=17)** — Entwickler-Fragen

---

**[🌐 Sprache wählen](languages)** — English · Français · Deutsch

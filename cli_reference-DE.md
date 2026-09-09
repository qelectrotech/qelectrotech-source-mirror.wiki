# Befehlszeilen-Referenz

Vollständiger Leitfaden der CLI-Optionen und -Funktionen von QElectroTech.

## Grundoptionen

### Hilfe Anzeigen

```bash
qelectrotech --help
qelectrotech -h
```

Zeigt alle verfügbaren Optionen an.

### Version

```bash
qelectrotech --version
qelectrotech -v
```

Zeigt die QElectroTech-Version an.

## Dateien Öffnen

### Projekt Öffnen

```bash
qelectrotech meinprojekt.qet
qelectrotech /pfad/zum/project.qet
```

Öffnet die angegebene Projektdatei.

### Mehrere Projekte Öffnen

```bash
qelectrotech projekt1.qet projekt2.qet projekt3.qet
```

Öffnet mehrere Dateien.

## Headless Export

### In PDF Exportieren

```bash
qelectrotech projekt.qet --export-pdf ausgabe.pdf
```

Exportiert das Projekt als PDF.

### In PNG Exportieren

```bash
qelectrotech projekt.qet --export-png ausgabe.png --dpi 300
```

Exportiert mit angegebener Auflösung in PNG.

### In SVG Exportieren

```bash
qelectrotech projekt.qet --export-svg ausgabe.svg
```

Exportiert in Vektorformat SVG.

## Steueroptionen

### Headless-Modus

```bash
qelectrotech --headless projekt.qet --export-pdf ausgabe.pdf
```

Führt ohne grafische Benutzeroberfläche aus.

### Arbeitsverzeichnis

```bash
qelectrotech --wd /pfad/zum/workdir projekt.qet
```

Legt das Arbeitsverzeichnis fest.

### Protokolldatei

```bash
qelectrotech --log-file ausgabe.log projekt.qet
```

Schreibt Logs in eine Datei.

## Automatisierung und Scripting

### Batch-Scripting

```bash
# Konvertieren Sie 100 Dateien
for f in *.qet; do
  qelectrotech "$f" --export-pdf "${f%.qet}.pdf"
done
```

### Exportergebnisse

Exporte erstellen Dateien im angegebenen Verzeichnis. Beispiel:

```bash
qelectrotech schematica.qet --export-pdf output/ --dpi 150
```

Erstellt `output/schematica.pdf` mit 150 DPI Auflösung.

## Umgebungsvariablen

```bash
# Plugin-Verzeichnis festlegen
export QET_PLUGIN_PATH=/pfad/zu/plugins

# Element-Verzeichnis festlegen
export QET_ELEMENT_PATH=/pfad/zu/elements

# QET starten
qelectrotech projekt.qet
```

## Häufige Beispiele

### Batch-Konvertierung

```bash
#!/bin/bash
for qet in *.qet; do
  qelectrotech "$qet" --headless --export-pdf "${qet%.qet}.pdf"
  echo "Konvertiert: $qet"
done
```

### Mit Ordner Exportieren

```bash
qelectrotech projekt.qet \
  --headless \
  --export-pdf ./exports/diagramm.pdf \
  --dpi 300
```

### Automatisierte Verarbeitung

```bash
# Verarbeiten, exportieren und archivieren
qelectrotech data/schaltung.qet \
  --headless \
  --export-svg output/schaltung.svg
```

## Ressourcen

- **[Beitragen](contributing-DE)** — Beitragsanleitung
- **[API-Referenz](api_reference-DE)** — Python-Scripting und Plugins
- **[Forum](https://forum.qelectrotech.org/)** — Gemeinschafts-Support

---

**[🌐 Sprache wählen](languages)** — English · Français · Deutsch

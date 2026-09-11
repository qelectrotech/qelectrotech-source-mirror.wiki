# Benutzerhandbuch

Komplette Referenzbeschreibung für die Verwendung von QElectroTech zum Erstellen von Stromlaufplänen, Schaltplänen und Automatisierungszeichnungen.

## Inhaltsverzeichnis

1. [Grundlagen](#grundlagen)
2. [Benutzeroberfläche](#benutzeroberfläche)
3. [Projekte und Folios](#projekte-und-folios)
4. [Mit Elementen arbeiten](#mit-elementen-arbeiten)
5. [Drähte und Leiter zeichnen](#drähte-und-leiter-zeichnen)
6. [Text, Beschriftungen und Anmerkungen](#text-beschriftungen-und-anmerkungen)
7. [Schema-Bearbeitung und Formatierung](#schema-bearbeitung-und-formatierung)
8. [Berichte und Dokumentation](#berichte-und-dokumentation)
9. [Export und Druck](#export-und-druck)
10. [Einstellungen und Voreinstellungen](#einstellungen-und-voreinstellungen)
11. [Fortgeschrittene Themen](#fortgeschrittene-themen)
12. [Fehlerbehebung](#fehlerbehebung)

---

## Grundlagen

### QElectroTech starten

**Linux/macOS/Windows:**
- Doppelklicken Sie auf die QElectroTech-Anwendung
- Oder starten Sie vom Terminal: `qelectrotech`

**Plattformspezifisch:**
- **Linux:** Auch über Paketmanager verfügbar (`apt install qelectrotech`)
- **macOS:** Ziehen Sie die Anwendung vom Anwendungsordner zum Dock für schnellen Zugriff
- **Windows:** Heften Sie ans Startmenü oder Desktop an für schnellen Start

### Anwendung beenden

- **Datei → Beenden** (oder Datei → Beenden)
- Schließen Sie das Hauptfenster
- Speichern Sie Ihre Projekte vor dem Beenden

### Hilfe in QET erhalten

- **Hilfe → Handbuch** — Öffnet das offizielle PDF-Handbuch
- **Hilfe → Über** — Zeigt Version und Credits
- Rechtsklick auf Elemente für Kontexthilfe

---

## Benutzeroberfläche

### Hauptarbeitsbereich

```
┌─────────────────────────────────────────────────────────┐
│ Menüleiste (Datei, Bearbeitung, Ansicht, Einfügen, Werkzeuge, Hilfe)      │
├─────────────────────────────────────────────────────────┤
│  Symbolleiste (Auswahl, Draht, Text, Formen, etc.)           │
├─────────┬─────────────────────────────┬─────────────────┤
│ Projekt │                             │  Elementenpanel │
│ Panel   │   DIAGRAMM-LEINWAND         │  (Suche & Durchsuchen)
│         │   (Ihr Zeichenbereich)      │                 │
│ (Folios)│                             │  Eigenschaften  │
│         │                             │  (Markiertes Element)│
├─────────┴─────────────────────────────┴─────────────────┤
│ Statusleiste (Koordinaten, Zoom, Aktueller Modus)          │
└─────────────────────────────────────────────────────────┘
```

### Wichtigste Panels

**Elementenpanel (rechte Seite)**
- Suchfeld zum Suchen von Komponenten
- Kategorien zum Durchsuchen
- Ziehen Sie Elemente auf die Leinwand
- Zeigt "Master"-Elemente und Verbindungsinformationen

**Projektpanel (linke Seite)**
- Listet alle Folios (Seiten) in Ihrem Projekt auf
- Neue Folios hinzufügen (Diagramme)
- Folios organisieren und umbenennen
- Rechtsklick für Folio-Eigenschaften

**Symbolleiste**
- **Auswahlwerkzeug** — Objekte auswählen und verschieben
- **Draht-Werkzeug** — Elektrische Verbindungen zeichnen
- **Text-Werkzeug** — Beschriftungen und Anmerkungen hinzufügen
- **Form-Werkzeuge** — Rechtecke, Kreise, Polygone hinzufügen
- **Zoom-Steuerelemente** — Ansicht vergrößern/verkleinern

**Einstellungspanel (Windows-Menü)**
- Seitenpanels anzeigen/verbergen nach Bedarf
- Arbeitsbereich-Layout anpassen
- Benutzerdefinierte Arbeitsbereiche speichern

### Arbeitsbereich anpassen

- **Ansicht → Panels** — Seitenpanels anzeigen/verbergen
- **Ansicht → Symbolleisten** — Symbolleisten anzeigen/verbergen
- Ziehen Sie Panels zum Umpositionieren
- Doppelklicken Sie auf Panel-Tabs zum Dockeln/Abdockeln

---

## Projekte und Folios

### Neues Projekt erstellen

1. **Datei → Neues Projekt**
2. **Projekteinstellungen:**
   - **Seitengröße:** Wählen Sie A4, A3, Letter, Legal oder Benutzer definiert
   - **Ausrichtung:** Hochformat oder Querformat
   - **Randeinstellungen** (falls nötig)
3. Klicken Sie auf **OK**
4. Ihr leeres Projekt ist bereit

### Folios verstehen

Ein **Folio** ist eine einzelne Seite/ein Diagramm in Ihrem Projekt.

**Folio-Typen:**

- **Einschaltliniendarstellung** — Vereinfachte Darstellung (am häufigsten)
- **Mehrschaltliniendarstellung** — Detaillierte Verbindungsdetails
- **Steuerdiagramm** — Logik- und Steuerschaltungen

Neues Folio erstellen:
- Rechtsklick im Projektpanel → **Neues Folio**
- Wählen Sie Folio-Typ
- Legen Sie Titel und Eigenschaften fest

### Ihr Projekt organisieren

- **Folios umbenennen:** Rechtsklick auf Folio → **Umbenennen**
- **Folios neu ordnen:** Ziehen und ablegen im Projektpanel
- **Folios löschen:** Rechtsklick → **Löschen** (bestätigen)
- **Folio-Eigenschaften:** Rechtsklick → **Eigenschaften**
  - Titelblöcke-Informationen
  - Maßstab und Druckeinstellungen
  - Autor und Datum

### Projekte öffnen und speichern

**Öffnen:**
- **Datei → Zuletzt geöffnet** — Schneller Zugriff auf zuletzt verwendete Projekte
- **Datei → Öffnen** — Nach .qet-Dateien durchsuchen
- **Strg+O** (oder Cmd+O) — Tastaturkürzel

**Speichern:**
- **Datei → Speichern** — Aktuelles Projekt speichern (Strg+S)
- **Datei → Speichern unter** — Mit neuem Namen speichern
- **Automatisches Speichern** — In Einstellungen konfigurieren

**Dateiformat:**
- QElectroTech-Projekte werden als `.qet`-Dateien gespeichert
- XML-basiertes Format, menschenleserlich
- Kann bei Bedarf in Texteditor geöffnet werden

---

## Mit Elementen arbeiten

### Elemente finden

**Suchmethode:**
1. Geben Sie im **Suchfeld** oben im Elementenpanel ein
2. Ergebnisse erscheinen sofort während Sie tippen
3. Klicken Sie auf Element zum Auswählen für Platzierung

**Nach Kategorie durchsuchen:**
1. Erweitern Sie Kategorien im Elementenpanel
2. Kategorien organisiert nach Typ (Schalter, Relais, etc.)
3. Unterkategorien für spezifische Komponentenfamilien

**Häufige Kategorien:**
- 01_Misc — Verschiedene Symbole
- 03_Control — Steuergeräte und Logik
- 04_Energy — Stromerzeugung und -verteilung
- 10_Electrical — Standardelektrische Komponenten

### Elemente platzieren

**Drag & Drop:**
1. Klicken und halten Sie ein Element im Elementenpanel
2. Ziehen Sie auf Ihre Leinwand
3. Loslassen zum Platzieren
4. Element erscheint an Cursor-Position

**Mehrfachplatzierung:**
- Nicht im Elementenpanel loslassen, einfach mehrfach auf die Leinwand klicken
- Bequem zum Hinzufügen vieler gleicher Elemente

**Intelligente Drehung:**
- Element in ungefährer Winkelung platzieren
- Rechtsklick → **90° drehen** zum Anpassen
- Oder wählen Sie Element und drücken Sie **R**

### Elemente auswählen

**Einzelauswahl:**
- Klicken Sie auf Element mit Auswahlwerkzeug

**Mehrfachauswahl:**
- Halten Sie **Strg** (oder Cmd auf Mac) und klicken Sie auf Elemente
- Oder ziehen Sie ein Auswahlrechteck um mehrere Elemente

**Alle auswählen:**
- **Bearbeitung → Alles auswählen** (Strg+A)
- Oder verwenden Sie **Strg+A**

### Elemente verschieben und positionieren

**Verschieben:**
1. Klicken Sie auf Element zum Auswählen (Griffe erscheinen)
2. Ziehen Sie an neue Position
3. Halten Sie **Umschalt** um auf horizontal/vertikal beschränkt zu bleiben

**Präzisionspositionierung:**
- Verwenden Sie **Pfeiltasten** um markierte Elemente zu schieben
- Halten Sie **Umschalt** für größere Sprünge

**An Raster einrasten:**
- Elemente rasten standardmäßig an Raster ein
- Rastereinrasten umschalten: **Ansicht → An Raster einrasten**
- Rastergröße anpassen: **Einstellungen → Raster**

### Elemente duplizieren

**Kopieren und Einfügen:**
1. Wählen Sie Element(e) aus
2. **Strg+C** zum Kopieren
3. **Strg+V** zum Einfügen (wird versetzt vom Original angezeigt)
4. Ziehen Sie an endgültige Position

**Schnelles Duplizieren:**
1. Wählen Sie Element aus
2. **Bearbeitung → Duplizieren**
3. Neue Kopie erscheint in der Nähe

### Drehen und Spiegeln

**Drehen:**
- Wählen Sie Element aus
- Rechtsklick → **90° drehen**
- Oder drücken Sie **R** und klicken zum Drehen

**Spiegeln:**
- Rechtsklick → **Horizontal spiegeln** oder **Vertikal spiegeln**
- Oder verwenden Sie **H** oder **V** Tastaturkürzel

### Gruppieren und Sperren

**Position sperren:**
- Wählen Sie Element aus
- Rechtsklick → **Position sperren** (verhindert versehentliches Verschieben)
- Entsperren auf gleiche Weise zum Zulassen von Bewegung

**Erscheinungsbild sperren:**
- Text, Stil oder Verbindungen sperren
- Rechtsklick → **Eigenschaften** für Sperroptionen

### Elemente löschen

- Wählen Sie Element(e) aus
- Drücken Sie **Entfernen** Taste
- Oder Rechtsklick → **Löschen**
- Verwenden Sie **Strg+Z** um Löschen rückgängig zu machen

---

## Drähte und Leiter zeichnen

### Leiter verstehen

Ein **Leiter** ist eine elektrische Verbindung zwischen Elementen (Drähte/Leitungen).

**Typen:**
- **Einleiter** — Vereinfachte Darstellung
- **Mehrleiter** — Einzelne Leiterleitungen angezeigt

### Drähte zeichnen

**Basis-Drahtzeichnung:**
1. Klicken Sie auf das **Draht-Werkzeug** (Blitz-Symbol)
2. Klicken Sie auf einen **Anschluss** (Verbindungspunkt auf Element)
3. Bewegen Sie die Maus zum Zielanschluss
4. Klicken Sie zum Fertigstellen des Drahtes
5. Draht wird gezeichnet, automatisch geroutet

**Mehrschicht-Drähte:**
1. Klicken Sie auf ersten Anschluss (Startpunkt)
2. Klicken Sie auf Zwischenpunkte zum Routing
3. Klicken Sie auf finalen Anschluss (Endpunkt)
4. Drücken Sie **Escape** zum Beenden

**Draht-Routing:**
- Automatisches Routing erstellt typischerweise orthogonale (rechtwinklige) Pfade
- Klicken Sie auf Wegpunkte um Pfad zu kontrollieren
- Drücken Sie **Escape** um Draht abzubrechen

### Drähte bearbeiten

**Draht-Pfad ändern:**
1. Wählen Sie Draht aus (klicken Sie darauf)
2. Ziehen Sie Wegpunkte um Routing anzupassen
3. Rechtsklick auf Wegpunkt um ihn zu entfernen

**Draht löschen:**
- Wählen Sie Draht aus
- Drücken Sie **Entfernen**

**Draht teilen:**
- Klicken Sie mit Draht-Werkzeug auf Draht um Verbindungspunkt hinzuzufügen
- Platzieren Sie Element auf Draht um ihn automatisch zu teilen

**Drähte verbinden:**
- Drähte, die sich am Anschluss verbinden, verbinden sich automatisch
- Keine manuelle Verbindung nötig

### Draht-Eigenschaften

**Draht-Erscheinungsbild ändern:**
1. Rechtsklick auf Draht
2. Wählen Sie **Eigenschaften**
3. **Ändern Sie:**
   - Farbe (aus Farbpalette)
   - Stil (durchgezogen, gestrichelt, gepunktet)
   - Dicke (Linienbreite)

**Leiter-Eigenschaften:**
1. Rechtsklick auf Draht
2. Wählen Sie **Leiter-Eigenschaften**
3. **Legen Sie fest:**
   - Leitertyp (Phase, Neutralleiter, Masse, etc.)
   - Elektrische Eigenschaften
   - Nummerierungsschema

---

## Text, Beschriftungen und Anmerkungen

### Textbeschriftungen hinzufügen

**Text-Werkzeug Methode:**
1. Klicken Sie auf **Text-Werkzeug** (A-Symbol) in der Symbolleiste
2. Klicken Sie auf Leinwand wo Sie Text wünschen
3. Geben Sie Ihren Text ein
4. Klicken Sie anderswo um fertig zu werden

**Schnellbeschriftung auf Elementen/Drähten:**
1. Doppelklicken Sie auf Element oder Draht
2. Geben Sie Text ein (z.B. "S1" für Schalter 1)
3. Drücken Sie **Eingabe**
4. Beschriftung erscheint auf Objekt

### Drähte beschriften

Häufige Drahtbeschriftungen:
- **Signalnamen:** "L1", "L2", "N", "PE" (Masse)
- **Spannung:** "24V AC", "12V DC"
- **Funktion:** "Aktivieren", "Zurücksetzen", "Alarm"

Drahtbeschriftung hinzufügen:
1. Doppelklicken Sie auf Draht
2. Geben Sie Beschriftungstext ein
3. Drücken Sie **Eingabe**

### Elemente beschriften

Häufige Element-Beschriftungen:
- **Referenzbenennung:** "S1" (Schalter 1), "R1" (Relais 1), "M1" (Motor 1)
- **Komponentenwert:** "100kΩ", "10µF"
- **Beschreibung:** "Stromschalter", "Startknopf"

Element beschriften:
1. Doppelklicken Sie auf Element
2. Geben Sie Referenz ein (z.B. "Q1")
3. Drücken Sie **Eingabe**

### Dynamische Textfelder

Verwenden Sie Variablen, die automatisch gefüllt werden:

- **%id** — Element-ID/Referenznummer
- **%label** — Element-Beschriftung
- **%comment** — Kommentar-Text
- **%author** — Projektautor
- **%date** — Aktuelles Datum
- **%filename** — Projektdateiname

Beispiel: Fügen Sie Text "%date" hinzu und es wird automatisch das heutige Datum angezeigt.

### Textformatierung

**Schrift und Stil:**
1. Wählen Sie Textelement aus
2. Rechtsklick → **Eigenschaften**
3. **Konfigurieren Sie:**
   - Schriftfamilie (Arial, Times, etc.)
   - Größe (Punkte)
   - Farbe
   - Ausrichtung (horizontal, vertikal, 45°, etc.)

---

## Schema-Bearbeitung und Formatierung

### Auswahl und Organisation

**Alle Objekte auswählen:**
- **Bearbeitung → Alles auswählen** (Strg+A)

**Nach Typ auswählen:**
- **Bearbeitung → Auswählen** (Untermenü zum Auswählen spezifischer Typen)

**Mehrfach-Auswahl-Tipps:**
- Halten Sie **Strg** und klicken um zur Auswahl hinzuzufügen
- Umschalt+Klick um Bereich auszuwählen
- Ziehen Sie Feld um alle darin auszuwählen

### Ausrichtung und Verteilung

**Objekte ausrichten:**
1. Wählen Sie mehrere Objekte aus
2. Rechtsklick → **Ausrichten**
3. Wählen Sie: Links, Rechts, Oben, Unten, Mitte

**Abstände verteilen:**
1. Wählen Sie Objekte aus (3 oder mehr)
2. Rechtsklick → **Verteilen**
3. Gleichmäßig horizontal oder vertikal abstande

### Raster- und Einrastfunktionen

**Rastereinstellungen:**
- **Ansicht → An Raster einrasten** — Einrasten an/aus umschalten
- **Einstellungen → Raster** — Rastergröße anpassen
- Kleineres Raster = feinere Positionierung; größer = schnellere Platzierung

**Ausrichtungs-Tipps:**
- Einrasten für ordentliche, ausgerichtete Diagramme
- Deaktivieren für freie Platzierung
- Mit Tastaturkürzel umschalten

### Rückgängig und Wiederherstellen

**Rückgängig:**
- **Strg+Z** (oder Cmd+Z auf Mac)
- **Bearbeitung → Rückgängig** aus Menü
- Mehrere Schritte wiederholt rückgängig machen

**Wiederherstellen:**
- **Strg+Y** (oder Cmd+Umschalt+Z auf Mac)
- **Bearbeitung → Wiederherstellen** aus Menü
- Mehrere Schritte wiederholt wiederherstellen

### Zoom und Schwenken

**Zoom-Methoden:**
- **Scroll-Rad:** Oben zum Vergrößern, unten zum Verkleinern
- **+/-** Tasten: Vergrößern oder verkleinern
- **Strg+Scroll:** Feinkontroll Zoom
- **Ansicht → Zoom → An Seite anpassen:** Diagramm automatisch anpassen

**Schwenken (Ansicht verschieben):**
- **Mittlere Maustaste:** Klicken und ziehen zum Schwenken
- **Leertaste + Ziehen:** Leertaste halten und ziehen zum Schwenken
- **Pfeiltasten:** Ansicht schieben (wenn nichts ausgewählt)

---

## Berichte und Dokumentation

### Berichte generieren

Berichte erstellen automatisch Dokumentation aus Ihrem Schema:

**Verfügbare Berichte:**
1. **Nomenklatur** — Liste aller Elemente mit Referenznummern
2. **Leiter-Liste** — Alle Drähte mit Verbindungen und Eigenschaften
3. **Ein-/Ausgabe-Dokumentation** — Zusammenfassung von Ein- und Ausgängen

**Bericht erstellen:**
1. **Projekt → Berichte**
2. Wählen Sie Berichtstyp
3. **Konfigurieren Sie Optionen** (was einzubeziehen ist)
4. Generieren (exportiert in Datei)

---

## Export und Druck

### Diagramme drucken

**Druckvorschau:**
1. **Datei → Druckvorschau**
2. Sehen Sie wie Diagramm gedruckt wird
3. Passen Sie Einstellungen an falls nötig

**Druckeinstellungen:**
1. **Datei → Drucken**
2. **Konfigurieren Sie:**
   - Seitengröße und Ausrichtung
   - Farbe oder Schwarzweiß
   - Maßstab (an Seite anpassen, tatsächliche Größe, etc.)
3. Drucken Sie auf Drucker oder PDF

### Diagramme exportieren

**Export-Formate:**
- **PDF** — Professionelle Dokumente, beste zum Teilen
- **PNG** — Rasterbild, gut für Web
- **SVG** — Vektorformat, editierbar in anderer Software
- **[DXF](dxf-DE)** — CAD-Format für Zusammenarbeit (nur Umrisse und Text, siehe Grenzen)

**Export-Prozess:**
1. Wählen Sie Folio(s) zum Exportieren
2. **Datei → Exportieren**
3. Wählen Sie Format und Speicherort
4. Konfigurieren Sie Export-Optionen
5. Klicken Sie auf **Exportieren**

---

## Einstellungen und Voreinstellungen

### Anzeige und Erscheinungsbild

**Einstellungen → Anzeige:**
- Sprachauswahl
- Design (hell/dunkel)
- Schriftgröße und Rendering
- Farbschema

### Projekteinstellungen

**Einstellungen → Projekte:**
- Standardseitengröße
- Randeinstellungen
- Standardleiter
- Auto-Nummerierungsregeln

### Raster und Einrasten

**Einstellungen → Raster:**
- Rastergröße
- Raster anzeigen/verbergen
- Einrast-Abstand
- Rasterlinienstil

---

## Fortgeschrittene Themen

### Benutzerdefinierte Elemente erstellen

**[Den Element-Editor benutzen](element_editor-DE)** behandelt das Zeichnen
eines Elements im eingebauten Editor von QET — Werkzeuge, Klemmenplatzierung
und die Prüfungen beim Speichern. **[Elemente verknüpfen](element_linking-DE)**
behandelt, wie man daraus einen Master, Slave oder eine Klemme macht.
**[Elements XML](elements_XML)** dokumentiert direkt das resultierende
Dateiformat, für alle, die `.elmt`-Dateien ohne den Editor erzeugen.

### Element-Sammlungen und Bibliotheken

- Benutzerdefinierte Elemente organisieren
- Private Bibliotheken erstellen
- Mit Team oder Gemeinschaft teilen
- Zugriff auf Community-Element-Repository

### Multi-Benutzer-Workflows

- .qet-Dateien auf gemeinsamen Speicher speichern (Netzwerk-Laufwerk)
- Versionskontrolle (Git) für Diagramme verwenden
- Mit Team-Mitgliedern zusammenarbeiten
- Änderungen zusammenführen bei paralleler Arbeit

### Scripting und Automatisierung

QET hat **keine eingebettete Skriptsprache**. Automatisiert wird von außen:

- die **Kommandozeile ohne Oberfläche** — `--export-pdf`, `--export-bom`,
  `--export-wiring` und weitere, mit echten Rückgabewerten
- **direktes Bearbeiten des XML** — `.qet` und `.elmt` sind gewöhnliches XML

Siehe **[QElectroTech automatisieren](api_reference-DE)** und die
**[Kommandozeilen-Referenz](cli_reference-DE)**.

---

## Fehlerbehebung

### Häufige Probleme

**"Element verbindet sich nicht mit Draht"**
- Klicken Sie direkt auf Anschluss (kleiner Punkt)
- Nicht alle Punkte auf Element sind verbindbar
- Überprüfen Sie Element-Eigenschaften für Anschluss-Definitionen

**"Drähte kreuzen sich ohne Verbindung"**
- Drähte verbinden sich nur an Anschlüssen
- Sich kreuzende Linien verbinden sich nicht automatisch
- Verwenden Sie explizite Verbindung an Anschluss-Punkten

**"Diagramm ist langsam/Verzögerung"**
- Große Projekte mit vielen Elementen verlangsamen die Reaktionsfähigkeit
- Reduzieren Sie Zoom-Stufe um Leistung zu verbessern
- Deaktivieren Sie Rasteranzeige falls nicht nötig
- Schließen Sie unnötige Panels

**"Datei lässt sich nicht öffnen"**
- Beschädigte Datei oder Kompatibilitätsproblem
- Versuchen Sie in Texteditor zu öffnen um XML-Gültigkeit zu überprüfen
- Wiederherstellen aus Sicherung falls verfügbar

---

## Tastaturkürzel

| Aktion | Windows/Linux | macOS |
|--------|---|---|
| Neu | Strg+N | Cmd+N |
| Öffnen | Strg+O | Cmd+O |
| Speichern | Strg+S | Cmd+S |
| Drucken | Strg+P | Cmd+P |
| Rückgängig | Strg+Z | Cmd+Z |
| Wiederherstellen | Strg+Y | Cmd+Umschalt+Z |
| Alles auswählen | Strg+A | Cmd+A |
| Kopieren | Strg+C | Cmd+C |
| Einfügen | Strg+V | Cmd+V |
| Löschen | Entfernen | Entfernen |
| Drehen | R | R |
| Vergrößern | + | + |
| Verkleinern | - | - |
| An Seite anpassen | Strg+0 | Cmd+0 |

---

## Weitere Ressourcen

- **[Schnellstartanleitung](quick_start_guide-DE)** — Erste Schritte
- **[Tipps und Tricks](tips_and_tricks)** — Fortgeschrittene Workflows
- **[Häufig gestellte Fragen](faq-DE)** — Häufige Fragen
- **[Offizielles Handbuch](https://qelectrotech.github.io/qelectrotech-doc/)** — Vollständige Dokumentation
- **[Forum](https://forum.qelectrotech.org/)** — Gemeinschaftshilfe

---

## Hilfe erhalten

- **[Häufig gestellte Fragen](faq-DE)** — Schnelle Antworten
- **[Forum](https://forum.qelectrotech.org/)** — Fragen Sie die Gemeinschaft (sehr aktiv!)
- **[Probleme](https://github.com/qelectrotech/qelectrotech-source-mirror/issues)** — Fehler melden
- **[Elemente erstellen](elements_XML)** — Benutzerdefinierte Komponenten erstellen

---

**[🌐 Sprache wählen](languages)** — English · Français · Deutsch
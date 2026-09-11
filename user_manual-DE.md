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

**Datei → Neues Projekt** erstellt sofort ein leeres Projekt — es gibt bei
diesem Schritt keinen Assistenten und keinen Einstellungsdialog. Das neue
Projekt beginnt mit einem leeren Folio, unter Verwendung der geerbten
Standard-Rahmen-, Leiter- und Schriftfeldeinstellungen (siehe
**[Projekteigenschaften](project_XML)**, um Seitengröße, Ränder und weitere
Vorgaben anschließend zu ändern).

### Folios verstehen

Ein **Folio** ist eine einzelne Seite/ein Diagramm in Ihrem Projekt. QET
kennt keinen „Folio-Typ", den man beim Anlegen wählt — ein Folio ist ein
Folio, und was am Ende darauf zu sehen ist (Übersichtsschaltplan,
Stromlaufplan, Steuerlogik …), ergibt sich einzig aus dem, was Sie darauf
zeichnen.

Ein neues Folio legen Sie per Rechtsklick im Projektpanel →
**Folio hinzufügen** an. Es entsteht sofort, mit den im Projekt
hinterlegten Standardeinstellungen für Rahmen, Leiter und Schriftfeld —
auch hier ohne Dialog oder Typauswahl.

### Ihr Projekt organisieren

- **Folios umbenennen:** Rechtsklick auf Folio → **Umbenennen**
- **Folios neu ordnen:** Ziehen und ablegen im Projektpanel
- **Folios löschen:** Rechtsklick → **Löschen** (bestätigen)
- **Folio-Eigenschaften:** Rechtsklick → **Eigenschaften**
  - Schriftfeldinformationen — siehe
    **[Schriftfeldvorlagen](title_blocks-DE)**
  - Autor, Datum und weitere Schriftfeldfelder

### Projekte öffnen und speichern

**Öffnen:**
- **Datei → Zuletzt geöffnet** — Schneller Zugriff auf zuletzt verwendete Projekte
- **Datei → Öffnen** — Nach .qet-Dateien durchsuchen
- **Strg+O** (oder Cmd+O) — Tastaturkürzel

**Speichern:**
- **Datei → Speichern** — Aktuelles Projekt speichern (Strg+S)
- **Datei → Speichern unter** — Mit neuem Namen speichern
- QET schreibt im Hintergrund regelmäßig eine **Absicherungskopie** (kein
  einstellbares „automatisches Speichern" — es gibt keine Einstellung für
  dessen Intervall). Beendet sich QET unerwartet, bietet es beim nächsten
  Öffnen des Projekts an, diese Kopie wiederherzustellen.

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

Die obersten Kategorien der mitgelieferten Sammlung tragen Namen nach der
IEC-artigen Nummerierung — `10_allpole`, `20_logic`, `30_hydraulic`,
`50_pneumatic`, `60_energy` — jede mit mehreren Ebenen von
Unterkategorien. Es gibt keine feste kurze Liste, die man sich merken
müsste — durchsuchen Sie den Baum oder nutzen Sie das Suchfeld.

### Elemente platzieren

**Drag & Drop:**
1. Klicken und halten Sie ein Element im Elementenpanel
2. Ziehen Sie auf Ihre Leinwand
3. Loslassen zum Platzieren
4. Element erscheint an Cursor-Position

**Mehrfachplatzierung:**
- Nicht im Elementenpanel loslassen, einfach mehrfach auf die Leinwand klicken
- Bequem zum Hinzufügen vieler gleicher Elemente

**Nach dem Platzieren drehen:**
- Element auswählen und **Leertaste** drücken, um jeweils um 90° zu drehen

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
- Die Standard-Rastergröße wird auf der Einstellungsseite
  **Allgemein** festgelegt — siehe
  **[Einstellungsreferenz](preferences-DE)**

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

### Drehen

Wählen Sie das oder die Elemente aus und drücken Sie **Leertaste**, um um
90° zu drehen, oder Rechtsklick → **Drehen**. **Umschalt+Leertaste** dreht
eine Gruppenauswahl als Ganzes statt element­weise; **Strg+Leertaste** dreht
nur die Beschriftungen/Texte, nicht die Grafik.

Für auf einem Folio platzierte Elemente gibt es keine Spiegel-Funktion —
ein Symbol spiegelt man einmalig im **[Element-Editor](element_editor-DE)**,
indem man das Symbol selbst neu zeichnet oder spiegelt.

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

**Drähte verbinden sich nur an Anschlüssen** — zwei Drähte, die sich auf der
Zeichenfläche kreuzen, verbinden sich nicht, es sei denn, sie treffen sich
tatsächlich an einem Anschluss.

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

Ein dynamisches Textfeld kann einen lebenden Wert statt festen Textes
zeigen — die Beschriftung eines Elements, eine Folionummer, eine
Herstellerreferenz und mehr. Das ist eine eigene, vollständige
Variablensprache, und an verschiedenen Stellen gelten verschiedene
Variablen (eine Elementbeschriftung hat nicht denselben Satz wie ein
Foliofeld). Die vollständige Referenz steht unter
**[Variablen und Formeln](variables-DE)** — es lohnt sich, dort
nachzuschlagen, bevor man einen Variablennamen rät: Eine nicht erkannte
Variable bleibt stillschweigend als wörtlicher Text stehen, statt als
Fehler gemeldet zu werden.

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

Ein eigenes „Berichte"-Menü gibt es nicht: Eine Stückliste oder eine
Verdrahtungsliste entsteht über **Datei → Export**, oder ohne Oberfläche
über die Kommandozeile (`--export-bom`, `--export-wiring`,
`--export-nets`, `--export-links`). Die vollständige Liste steht unter
**[QElectroTech automatisieren](api_reference-DE)**, was jede davon
tatsächlich abfragt, unter **[Die Projektdatenbank](project_database-DE)**.

---

## Export und Druck

### Diagramme drucken

**Datei → Drucken (Strg+P)** öffnet zuerst den systemeigenen Druckdialog,
um einen Drucker zu wählen (Papiergröße, Duplex, Farbe oder Graustufen —
was auch immer der Treiber bietet; das sind keine QET-Einstellungen). Die
Bestätigung dort öffnet ein **Druckfenster mit Live-Vorschau** — dasselbe
Fenster wie bei Datei → Als PDF exportieren, das den Systemdialog
überspringt und direkt hierher führt. In diesem Fenster wählen Sie, welche
Folios einbezogen werden, ob Leiterfarben erhalten bleiben, und richten
die Seite über eine eigene Schaltfläche **Seite einrichten** ein (unter
Windows beim PDF-Export deaktiviert). Einen eigenen Menüpunkt
„Druckvorschau" gibt es nicht, ebenso wenig eine manuelle
Maßstabseinstellung — ein Folio wird automatisch an die Seite angepasst.

**Drahtbeschriftungen (Leiter) sind gewöhnlicher Folio-Inhalt, keine
eigene Druckfunktion.** Sie werden wie jedes andere Element mit dem Folio
gedruckt oder exportiert — es gibt keinen eigenen Schalter, um sie ein-
oder auszublenden (anders als bei Klemmenmarkierungen, die einen solchen
haben — siehe **[Einstellungsreferenz](preferences-DE)** §3).

**QET hat keinen eingebauten Drucker für physische
Drahtmarkierungs-/Aderendhülsen-Etiketten.** Dafür exportieren Sie die
Verdrahtungsliste als CSV (Menü *Projekt*, oder `--export-wiring`) und
speisen sie in die eigene Software eines Etikettendruckers ein — siehe
**[QElectroTech automatisieren](api_reference-DE)**, das den real
genutzten Arbeitsablauf (Brady, WAGO, Phoenix Contact) und eine bekannte
Einschränkung mit doppelten Zeilen bei größeren Aufträgen behandelt.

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

*Bearbeiten → Einstellungen* öffnet **fünf** Seiten: **Allgemein**,
**Neues Projekt**, **Export**, **Drucken** und **Tastenkürzel**. Es gibt
keine eigene Kategorie „Anzeige" oder „Raster" — beide liegen unter
Allgemein. Was jede Seite tatsächlich steuert, steht unter
**[Einstellungsreferenz](preferences-DE)**.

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

**[Sammlungen verwalten](collection_browser-DE)** behandelt das Organisieren
von Ordnern, das Verschieben und Löschen von Elementen, und welche der drei
Sammlungen (gemeinsam/eigen/Firma) sich tatsächlich bearbeiten lässt.

### Multi-Benutzer-Workflows

QET hat keine eingebaute Funktion für gemeinsames oder mehrbenutzerfähiges
Bearbeiten — eine `.qet`-Datei wird immer von einer Instanz zur Zeit
bearbeitet, wie jedes andere Dokument auch (siehe
**[Die Projektdatenbank](project_database-DE)**: Selbst der Abfrage-Cache im
Speicher ist je Prozess, nicht gemeinsam genutzt). Zwei praktische
Möglichkeiten, wenn mehrere Personen am selben Projekt arbeiten müssen:

- **Nach Folio aufteilen.** Da ein Projekt aus Folios in einer Datei
  besteht, vermeidet die Absprache, wer welches Folio betreut,
  Kollisionen von vornherein.
- **Versionskontrolle (Git o. Ä.) auf der `.qet`-Datei.** Das funktioniert,
  wenn man sich abwechselt, doch ein echter **Merge-Konflikt ist ein
  Konflikt in rohem XML**, keine strukturierte Zusammenführung von
  Schaltplänen — ihn zu lösen heißt, das XML von Hand zu bearbeiten oder
  eine Seite komplett zu übernehmen. Planen Sie mit „eine Person nach der
  anderen", nicht mit gleichzeitigem Bearbeiten.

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
| Auswahl drehen | Leertaste | Leertaste |
| Gruppe als Ganzes drehen | Umschalt+Leertaste | Umschalt+Leertaste |
| Vergrößern | Strg++ | Cmd++ |
| Verkleinern | Strg+- | Cmd+- |
| An Seite anpassen | Strg+9 | Cmd+9 |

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
# Tipps und Tricks

Fortgeschrittene Workflows, Techniken und Best Practices um QElectroTech zu beherrschen und professionelle Diagramme effizient zu erstellen.

---

## Schneller Zeichnen

### Power-Moves zum Draht-Zeichnen

**Schnelle Multi-Segment-Drähte :**
1. Klicken Sie auf Draht-Werkzeug
2. Klicken Sie auf Start-Anschluss
3. Klicken Sie auf Waypoints zum Routing
4. Klicken Sie auf End-Anschluss
5. Drücken Sie **Escape** zum Beenden
6. Wiederholen Sie ohne Werkzeug erneut auszuwählen — bleibt aktiv

**Shortcut :** Drähte bleiben während des Zeichnens ausgewählt ; erstellen Sie mehrere Drähte ohne Werkzeug erneut zu klicken.

**Intelligentes Routing :**
- Lassen Sie QET automatisch-routen wenn Elemente ausgerichtet sind
- Klicken Sie auf Waypoints um automatisches Routing zu überschreiben
- Waypoints durch Rechtsklick löschen
- Drücken Sie **Escape** während Zeichnung um ohne Erstellung abzubrechen

**Parallele Drähte :**
- Zeichnen Sie ersten Draht
- Wählen Sie ihn aus, kopieren (Strg+C), einfügen (Strg+V)
- Ziehen Sie eingefügten Draht an neuen Ort
- Spart manuelles Routing-Zeit für komplexe Diagramme

### Schnelle Element-Platzierung

**Kontinuierliche Platzierung :**
1. Klicken Sie auf Element im Elementenpanel (nicht loslassen)
2. Halten Sie weiter, klicken Sie mehrfach auf Leinwand
3. Platziert Element wiederholt — effizient für viele identische Komponenten

**Ausrichtungs-Shortcuts :**
- Ziehen Sie Element nah an einen anderen → rastet automatisch ein
- Halten Sie **Umschalt** beim Ziehen → auf horizontal/vertikal beschränkt
- Raster-Einrasten macht ordentliche Layouts automatisch

**Schnelle Drehung :**
- Platzieren Sie Element
- Drücken Sie **R** um Drehungsmodus zu umschalten
- Klicken Sie um 90° zu drehen
- Oder Rechtsklick → Drehung 90°

### Auswahlechniken

**Multi-Select-Tricks :**
- **Strg+Klick** auf Elemente einzeln um zur Auswahl hinzuzufügen
- Ziehen Sie Auswahlbox um alles darin auszuwählen
- **Bearbeitung → Alles Auswählen** (Strg+A) für ganzes Diagramm
- **Bearbeitung → Auswählen** → nach Typ (alle Schalter, alle Motoren wählen, etc.)

**Intelligente Kopieren :**
1. Wählen Sie Element(e) aus
2. **Strg+C** zum Kopieren
3. **Strg+V** zum Einfügen (versetzt vom Original angezeigt)
4. **Ziehen zur Position** (Versatz hilft Überlappung zu vermeiden)
5. Wiederholen Sie Strg+V für mehrere Kopien

**Duplizierungs-Trick :**
- Wählen Sie Element aus
- **Bearbeitung → Duplizieren** (oder Menü nutzen)
- Neue Kopie in der Nähe platziert
- Schnelle Weg um manuelle Positionierung zu vermeiden

---

## Organisation und Navigation

### Große Projekte Meistern

**Folio-Strategie :**
- **Ein Folio pro Hauptsektion :** Stromversorgung, Motor-Steuerung, Ausgänge, Sicherheit, etc.
- **Klare Benennung :** "01-Stromverteilung", "02-Motor-Steuerung", "03-Sicherheit"
- **Kreuzverweisung :** Auto-xref für Inter-Folio-Verbindungen nutzen

**Benennungskonventionen** (Best Practices) :

Für **Elemente :**
- Nutzen Sie **Referenz-Bezeichner :** S1, S2, R1, M1, U1 (Schalter, Relais, Motor, IC)
- Hilft Komponenten in Stücklisten identifizieren
- Macht Fehlerbehebung einfacher

Für **Drähte :**
- Nutzen Sie **Signal-Namen :** "Aktivieren", "Geschwindigkeit_Feedback", "Alarm"
- Elektrische Eigenschaften : "24V", "GND", "Signal"
- Verbessert Lesbarkeit und Dokumentation

**Hierarchische Organisation :**
- Ebene 1 : Einzelnes Folio (einfache Projekte)
- Ebene 2 : 3-5 Folios (mittlere Projekte)
- Ebene 3 : 10+ Folios (in mehrere Dateien teilen)

### Wie ein Profi Navigieren

**Zoom-Shortcuts :**
- **+ Taste :** Vergrößern
- **- Taste :** Verkleinern
- **Strg+0** (Cmd+0 Mac) : An Seite anpassen
- **Maus-Rad :** Feines Zoom-Kontrolle
- **Strg+Scroll :** Präzisions-Zoom

**Pan-Tricks :**
- Halten Sie **Leertaste + ziehen** um zu schwenken ohne auszuwählen
- **Mittlere Maustaste** ziehen zum Schwenken
- **Pfeiltasten** Ansicht schieben (wenn nichts ausgewählt)

**Schnelle Navigation :**
- **Projektpanel** (links) : Auf Folio klicken um dorthin zu springen
- **Tab-Taste :** Durch Folios zyklisch (wenn verfügbar)
- **Ansicht → Gehe Zu** (wenn verfügbar) : Zu spezifischem Folio springen

### Farbcodierung für Klarheit

**Draht-Farben Sinnvoll Nutzen :**
- **Rot** → Stromversorgung/Phase
- **Blau/Grün** → Neutralleiter/Masse
- **Gelb** → Sicherheit/Fehler
- **Grau** → Signale/Steuerung
- Verbessert Lesbarkeit auf einen Blick

**Element-Färbung :**
- Rechtsklick Element → Eigenschaften
- Hintergrund/Umriss-Farben zuweisen
- Nach Funktion oder Typ gruppieren
- Hilft Abschnitte visuell zu unterscheiden

---

## Professionelle Dokumentation Erstellen

### Standards für Qualitäts-Schaltpläne

**IEC-Normen-Konformität :**
- Nutzen Sie IEC-Symbole (in QET enthalten)
- Folgen Sie IEC 81346-Klassifikation
- Konsistente Symbol-Größe und Abstände
- Klare Signal-Fluss-Richtung

**Gute Diagramm-Gewohnheiten :**
1. **Eine Funktion pro Folio** — Leichter zu verstehen
2. **Logischer Fluss** — Links nach rechts, oben nach unten
3. **Konsistente Abstände** — Raster-Ausrichtung nutzen
4. **Minimales Kreuzen** — Komplexität reduzieren
5. **Klare Beschriftungen** — Jeder Draht und Element

**Beschriftungs-Best-Practices :**

| Element | Beschriftung | Draht-Beschriftung |
|---------|--------|-----------|
| Schalter | S1, S2, S3 | "Aktivieren", "Zurücksetzen" |
| Relais | R1, R2 | "Alarm", "Auslösen" |
| Motoren | M1, M2 | "Laufen", "Stopp" |
| Sensoren | B1, B2 (Nähe) | "Sensor 1" |
| Stromversorgung | U1 (Versorgung) | "24V", "GND", "Phase" |

### Automatisch Dokumentation Generieren

**Auto-Nummerierte Berichte :**
1. **Projekt → Berichte** → Nomenclatur
2. Erstellt Element-Liste mit Zählung
3. Nützlich für Stücklisten
4. Zu Datei exportieren oder drucken

**Leiter-Dokumentation :**
1. **Projekt → Berichte** → Leiter-Liste
2. Alle Verbindungen auflisten
3. Zur Herstellung exportieren
4. Nützlich für Verdrahtungs-Techniker

**Nummerierungs-Schemen :**
- **Elemente :** Auto-nummerierung als S1, S2, R1, R2, etc.
- **Leiter :** Auto-nummerierung L1, L2, L3, N, PE, etc.
- **Folios :** Konsistente Benennung nutzen : "Blatt 1 von 10"

---

## Fortgeschrittene Element-Verwaltung

### Eine Wiederverwendbare Element-Bibliothek Erstellen

**Benutzerdefinierte Elemente Entwerfen :**
1. Wiederholte Muster in Ihrer Arbeit identifizieren
2. Als benutzerdefinierte Elemente erstellen (.elmt Dateien)
3. Anschlüsse für Verbindungen definieren
4. Metadaten hinzufügen (Eigenschaften, Informationen)

**Beispiele zum Erstellen :**
- Komplexe Subsystem-Blöcke (Controller-Einheiten)
- Ihre Unternehmens-Standard-Komponenten
- Industrie-spezifische Symbole nicht in Bibliothek
- Benutzerdefinierte Logik oder Steuer-Blöcke

**Über Projekte Teilen :**
- Speichern Sie .elmt Dateien in gemeinsamen Ordner
- Team-Mitglieder importieren über Elementenpanel
- Hält Konsistenz
- Spart Zeit auf wiederholte Entwürfe

**Ihre Bibliothek Pflegen :**
- Version benutzerdefinierte Elemente
- Dokumentieren Sie was jedes macht
- Aktualisieren wenn Standards ändern
- Sicherungs-Kopien behalten

### Sammlungen Organisieren

**Sammlungs-Strategie :**
- Gruppieren nach Funktion : Stromversorgung, Steuerung, Sensoren, etc.
- Gruppieren nach Hersteller für spezifische Produkte
- Unternehmens-Standard-Bibliothek erstellen
- "Favoriten" für häufig verwendet hinzufügen

**Community-Elemente Zugreifen :**
- Durchsuchen Sie [Elements-Repository](https://github.com/qelectrotech/qelectrotech-elements)
- Neue Symbole herunterladen und importieren
- Tragen Sie Ihre eigenen bei
- Mit Gemeinschaft teilen

---

## Performance und Optimierung

### Große Komplexe Diagramme Handhaben

**Für 100+ Elemente :**
- **Raster-Anzeige deaktivieren** (Ansicht → Raster) wenn nicht nötig
- **Ungenutzte Panels schließen** (Ansicht → Panels) um Speicher freizugeben
- **Zur Arbeitsbereich zoomen** statt ganze Seite
- **In mehrere Folios teilen** wenn sehr groß

**Für 500+ Elemente :**
- **In separate .qet Dateien teilen** statt eine riesige Datei
- **Vereinfachte Symbole nutzen** (nur Umriss) in Übersichts-Diagrammen
- **Komplexe Abschnitte detaillieren** in separaten Diagrammen
- Verbessert sowohl Performance als auch Lesbarkeit

**Reaktivitäts-Tipps :**
- Speichern Sie häufig (Strg+S) um Datenverlust zu reduzieren
- Machen Sie nicht rückgängig extrem weit zurück ; kann Performance verlangsamen
- Schließen Sie Dateien die Sie nicht aktiv bearbeiten
- Starten Sie QET gelegentlich neu für frischen Speicher

### Dateigröße Reduzieren

**Bereinigungs-Techniken :**
- **Ungenutzte Elemente löschen** (wählen, Entfernen drücken)
- **Extra Drähte entfernen** (alte Entwürfe aufräumen)
- **Symbole konsolidieren** (eine Bibliothek-Symbol statt vielen nutzen)

**Speicherplatz Sparen :**
- **Datei → Speichern** (nicht Speichern Unter) überschreibt aktuell, effizient
- **PNG-Export** zur Archivierung (kleiner als .qet wenn Größe zählt)
- Komprimieren Sie .qet Dateien wenn begrenztem Speicher

---

## Zusammenarbeit Workflows

### Team-Projekt-Management

**Basis-Sharing :**
1. Jeder Team-Mitglied arbeitet an **unterschiedlichen Folios**
2. Speichern Sie .qet Datei auf **gemeinsamen Netzwerk-Laufwerk**
3. Arbeiten Sie nacheinander (einer zur Zeit) oder parallel (unterschiedliche Folios)
4. Zusammenführen von Änderungen manuell wenn selbes Folio bearbeitet

**Git-Integration :**
1. **Git initialisieren** im Projekt-Verzeichnis
2. .qet Dateien zu Repository begehen
3. Jeder Team-Mitglied Zweig für ihre Arbeit
4. Über Pull-Anfrage zusammenführen
5. XML-Konflikte auflösen wenn nötig

**Best Practices :**
- **Kommunizieren** wer worauf arbeitet
- **Häufig speichern** um Konflikte zu vermeiden
- **Sinnvolle Namen** für Dateien und Folios nutzen
- **Änderungen dokumentieren** in Commit-Nachrichten oder Notizen

### Arbeit von Mehreren Mitwirkenden Kombinieren

**Manuelles Zusammenführen :**
1. Öffnen Sie **Version A** des Diagramms
2. Exportieren Sie Abschnitte als PNG/SVG
3. Öffnen Sie **Version B** (Basis)
4. Kopieren Sie Elemente von Version A in Version B
5. Lösen Sie Konflikte (sich überlappende Elemente)

**Git-Zusammenführung :**
1. Beide Mitwirkende Zweige pushen
2. Erstellen Sie **Pull-Anfrage** mit Änderungen
3. Überprüfen Sie Unterschiede (XML-Diffs)
4. **Zusammenführen** wenn bereit
5. Passen Sie Konflikte in ergebnis .qet manuell an

---

## Export und Ausgabe Workflows

### Professionelle Dokument-Generierung

**PDF-Workflow (Beste zum Teilen) :**
1. Stellen Sie sicher dass alle Folios vollständig und beschriftet sind
2. **Datei → Drucken** oder **Export → PDF**
3. Konfigurieren Sie : Maßstab, Farbe/S&W, Ränder
4. PDF generieren
5. Mit Kunden, Mitarbeitern, Installateurs teilen

**SVG-Export (Zur Bearbeitung) :**
1. **Datei → Export → SVG**
2. Exportiert als Vektorformat
3. Editierbar in Inkscape, Adobe Illustrator
4. Gut zur weiteren Verfeinerung in anderen Tools

**PNG/JPG (Für Web/Dokumente) :**
1. **Datei → Export → PNG** (oder JPG)
2. Auflösung wählen (DPI)
3. Gut zum Einbetten in Dokumente, Web-Seiten
4. Nicht editierbar aber teilbar

**Multi-Format-Export :**
1. Dokumentation in mehreren Formaten generieren
2. PDF für offizielle Dokumente nutzen
3. PNG für Web-Einbindung nutzen
4. SVG für zukünftige Bearbeitung nutzen
5. Archivierungs-Strategie

### Stücklisten und Teile-Listen

**Automatisch Generieren :**
1. **Projekt → Berichte → Nomenclatur**
2. Erstellt Element-Zählung und Referenz-Liste
3. Zu **CSV** für Tabellenkalkulation exportieren
4. Zum Einkaufen, Bestandsverwaltung nutzen

**CSV-Workflow :**
1. Nomenclatur als CSV exportieren
2. In Excel/Google Sheets öffnen
3. Hersteller-Informationen, Kosten hinzufügen
4. Teile-Liste in Tabellenkalkulation pflegen
5. Referenz während Montage

---

## Fortgeschrittene Techniken

### Dynamische Textfelder Nutzen

**Verfügbare Variablen :**
- **%id** — Element-ID/Referenz
- **%label** — Element-Beschriftung
- **%comment** — Benutzerdefinierter Kommentar
- **%author** — Projekt-Autor
- **%date** — Aktuelles Datum
- **%filename** — Datei-Name

**Beispiel :** Fügen Sie Text "%date" hinzu → zeigt "2026-09-09" an

### Tastatur-Shortcut Meisterschaft

**Wesentliche Shortcuts :**
| Aktion | Shortcut |
|--------|----------|
| Neu | Strg+N |
| Öffnen | Strg+O |
| Speichern | Strg+S |
| Drucken | Strg+P |
| Rückgängig | Strg+Z |
| Wiederherstellen | Strg+Y |
| Alles Auswählen | Strg+A |
| Kopieren | Strg+C |
| Einfügen | Strg+V |
| Löschen | Löschen |
| Drehung | R |
| Vergrößern | + |
| Verkleinern | - |
| An Seite Anpassen | Strg+0 |

**Power-User-Serie :**
- Lernen Sie 5 Shortcuts auf einmal
- Üben Sie bis zur Muskelgedächtnis
- Bauen Sie Geschwindigkeit schrittweise auf
- Erhöht Produktivität dramatisch

---

## Fehlerbehebungs-Tipps

### Häufige Probleme und Lösungen

**"Drähte verbinden sich nicht"**
- Stellen Sie sicher dass Sie direkt auf Anschlüsse klicken (kleine Punkte)
- Nicht alle Punkte auf Symbolen sind verbindbar
- Überprüfen Sie Element-Definition für Anschluss-Standorte

**"Elemente sehen nach Drehung falsch aus"**
- Einige Symbole sind nicht symmetrisch
- Drehen Sie vor Platzierungs-Abschluss wenn möglich
- Oder nutzen Sie einfacheres Symbol und drehen Sie nach

**"Diagramm ist langsam"**
- Große Projekte (500+ Elemente) können verzögern
- In mehrere Dateien teilen
- Ungenutzte Panels schließen
- QET speichern und neu starten

**"Arbeit verloren/Datei beschädigt"**
- Auto-Speichern standardmäßig aktiviert (in Einstellungen prüfen)
- Wiederherstellen von Auto-Speicherungs-Sicherung
- .qet Dateien unter Versionskontrolle behalten
- Regelmäßige manuelle Sicherungen empfohlen

### Wiederherstellungs-Strategien

**Datei-Beschädigung :**
1. Überprüfen Sie Sicherungs-/Auto-Speicherungs-Dateien
2. Öffnen Sie .qet in Texteditor (es ist XML)
3. Suchen Sie nach offensichtlicher Beschädigung
4. Versuchen Sie in verschiedener QET-Version zu öffnen

**Versehentliches Löschen :**
- Nutzen Sie **Strg+Z** sofort nach Fehler
- Annullierungs-Verlauf sehr tief (viele Schritte zurück möglich)
- Versionskontrolle (.git) hat ganzen Verlauf

---

## Industrie-Spezifische Workflows

### Industrielle Steuer-Systeme
1. Stromverteilungs-Folio erstellen
2. SPS/Controller-Folio erstellen
3. E/A-Terminals-Folio erstellen
4. Sensor/Aktuator-Folio erstellen
5. Kreuzverweis zwischen Folios nutzen
6. Verdrahtungs-Liste für Techniker generieren

### Automobil-Verdrahtung
1. Ein Folio pro Hauptsystem (Motor, Lichter, Klima)
2. Mit Draht-Gauge beschriften (AWG)
3. Nach Standard Farb-kodieren
4. Zur Herstellung/Montage-Anweisungen exportieren

### Haus-Automation
1. Stromverteilungs-Diagramm
2. Schalter/Steckdosen-Layout-Diagramm
3. Netzwerk/Kontroll-Diagramm
4. Geräte-Konnektivitäts-Diagramm
5. Für Elektriker und Hausbesitzer generieren

### Solar/Erneuerbare Energien
1. Stromerzeugung (Paneele, Wechselrichter)
2. Batterie-Speicher (wenn zutreffend)
3. AC-Verteilung
4. Erdung und Sicherheit
5. Metering und Überwachung

---

## Lernpfad

**Hier Starten :**
1. **[Schnellstartanleitung](quick_start_guide-DE)** — Grundlegende Fertigkeiten
2. **[Benutzerhandbuch](user_manual-DE)** — Alle Funktionen

**Fertigkeiten Aufbauen :**
3. Einfache Projekte erstellen (5-10 Elemente)
4. Multi-Folio-Projekte versuchen
5. Export und Berichte lernen
6. Benutzerdefinierte Elemente erstellen

**Fortgeschritten Meistern :**
7. Mit Team zusammenarbeiten
8. Element-Bibliotheken bauen
9. Berichts-Erstellung automatisieren
10. Workflows für Ihre Industrie entwickeln

---

## Ressourcen

- **[Benutzerhandbuch](user_manual-DE)** — Vollständige Referenz
- **[FAQ](faq-DE)** — Häufige Fragen
- **[Forum](https://forum.qelectrotech.org/)** — Fragen Sie Gemeinschaft
- **[YouTube-Tutorials](https://www.youtube.com/user/scorpio8101/videos)** — Video-Guides
- **[Beispiel-Projekte](https://download.qelectrotech.org/qet/schemas_pdf)** — Praktische Beispiele

---

## Teilen Sie Ihre Tipps !

Großen Workflow gefunden ? Technik zum Teilen ?

→ **[Auf Forum Posten](https://forum.qelectrotech.org/)** um Ihre Tipps mit der Gemeinschaft zu teilen !

---

**[🌐 Sprache wählen](languages)** — English · Français · Deutsch
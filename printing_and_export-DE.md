# Drucken und exportieren

Eine Zeichnung aus QElectroTech herauszubekommen führt über einen von drei
Wegen — und das sind nicht dieselben Optionen mit anderen Schaltflächen: sie
haben unterschiedliche Einstellungen und unterschiedliche Vorgaben.

| Sie wollen | Nehmen Sie | Was es ist |
|---|---|---|
| Papier oder ein PDF | **Datei → Drucken** oder **Datei → Als PDF speichern** | dasselbe Fenster, nur mit anderem Ausgabeformat |
| PNG, JPEG, BMP, SVG oder DXF | **Datei → Exportieren** | ein Fenster mit einer Zeile je Seite und eigenen Maßen |
| dasselbe aus einem Skript | `qelectrotech --export-pdf` / `--export-png` / `--export-svg` | siehe **[Kommandozeilenreferenz](cli_reference)** |

Quellen: `sources/print/projectprintwindow.{ui,cpp}`,
`sources/exportpropertieswidget.cpp`, `sources/exportproperties.cpp`,
`lang/qet_de.ts`.

---

## 1. Drucken und PDF sind dasselbe Fenster

**Datei → Als PDF speichern** öffnet das Druckfenster mit dem Ausgabeformat PDF.
Alles Folgende gilt für beides.

Sie sehen die Liste **Zu druckende Seiten:** mit **Alles auswählen** /
**Auswahl aufheben**, eine Vorschau und diese Optionen:

| Option | Vorgabe | Wirkung |
|---|---|---|
| **Seite an Seitengröße anpassen** | ein | skaliert jede Seite auf das Papier. Ausschalten für Originalmaßstab — dann ggf. über mehrere Blätter |
| **Gesamte Blattfläche verwenden** | aus | ignoriert den nicht bedruckbaren Rand des Druckers. Nur einschalten, wenn der Drucker das wirklich kann |
| **Zeichnungsrahmen zeichnen** | ein | der Rahmen mit Zeilen- und Spaltenköpfen |
| **Schriftfeld zeichnen** | ein | das Schriftfeld |
| **Leiterfarben erhalten** | ein | druckt Drähte farbig statt schwarz |
| **Anschlüsse zeichnen** | aus | die Anschlussmarken an Bauteilen |
| **Klemmenbezeichnungen einzeichnen** | aus | deren Beschriftungen |
| **Angaben zu den Komponenten eintragen** | aus | **nur PDF** — siehe unten |

Eine Rasteroption gibt es hier bewusst **nicht**: das Raster des Editors wird nie
gedruckt.

Die Einstellungen werden unter `print/default/…` gemerkt, getrennt von denen des
Bildexports — das eine einzustellen stellt das andere nicht ein.

### Seiten nach Datum auswählen

Über der Liste steht ein Datumsfilter — **Alle Daten**, **Ab Datum:**, sowie die
Variante für ein genaues Datum. Er filtert nicht den Ausdruck, sondern **setzt
und entfernt die Haken in der Seitenliste** anhand des Datums im Schriftfeld
jeder Seite.

| Auswahl | Hakt an |
|---|---|
| Alle Daten | jede Seite |
| Ab Datum | Seiten mit diesem oder späterem Datum |
| Zu diesem Datum | Seiten mit genau diesem Datum |

„Alles drucken, was seit dem 3. überarbeitet wurde“ wird so zu einem Klick statt
vierzig. Von Hand nachhaken können Sie weiterhin.

### Zwei Dinge, die ein QElectroTech-PDF tut, mit denen niemand rechnet

- **Querverweise werden anklickbar.** Seitenverweise und Querverweise werden zu
  internen Verknüpfungen: ein Klick im PDF springt auf die gemeinte Seite. Das
  geschieht automatisch, sowohl über die Oberfläche als auch über die
  Kommandozeile — nichts einzuschalten.
- **Komponentenangaben lassen sich als Notiz anhängen.** Mit **Angaben zu den
  Komponenten eintragen** — nur sichtbar, wenn die Ausgabe ein PDF ist — werden
  die Informationsfelder jedes Bauteils als aufklappbare PDF-Anmerkung
  angehängt. Seitenverweise und Slave-Bauteile werden dabei übersprungen.

---

## 2. Bilder exportieren

**Datei → Exportieren** ist ein anderes Fenster: eine Zeile je Seite, jeweils mit
**Dateiname**, **Maße** (Breite × Höhe), **Verhältnis beibehalten**,
**Größe zurücksetzen**, **Vorschau** und **In die Zwischenablage kopieren**.
Dazu **Alles auswählen** / **Auswahl aufheben**.

Formate:

| Format | Anmerkungen |
|---|---|
| **PNG (*.png)** | verlustfrei, der übliche Fall |
| **JPEG (*.jpg)** | verlustbehaftet; für Strichzeichnungen schlecht |
| **Bitmap (*.bmp)** | unkomprimiert |
| **SVG (*.svg)** | vektoriell — verlustfrei skalierbar, transparenter Hintergrund möglich |
| **DXF (*.dxf)** | vektoriell für den CAD-Austausch — siehe **[DXF-Import und -Export](dxf)**. Bilder sind im DXF-Export nicht enthalten |

### Die gemeinsamen Renderoptionen

Unter **Renderoptionen**, mit ihren Vorgaben:

| Option | Vorgabe | Anmerkungen |
|---|---|---|
| **Ganze Seite exportieren** | gewählt | die Seite **mit** Rahmen und Schriftfeld |
| **Nur Bauteile exportieren** | — | nur die Zeichnung, auf ihren Inhalt beschnitten |
| **Raster zeichnen** | aus | |
| **Zeichnungsrahmen zeichnen** | ein | |
| **Schriftfeld zeichnen** | ein | |
| **Anschlüsse zeichnen** | aus | |
| **Klemmenbezeichnungen einzeichnen** | aus | |
| **SVG: transparenter Hintergrund** | aus | nur SVG |
| **Leiterfarben erhalten** | ein | sonst werden Drähte schwarz ausgegeben |

Gemerkt unter `export/default/…`. Der **Zielordner:** ist voreingestellt Ihr
Dokumentenordner — und fällt darauf zurück, wenn der gespeicherte Ordner nicht
mehr existiert.

> **Hilfslinien sind keine Option.** Die Eigenschaft `draw_guides` existiert und
> wird in den Einstellungen gespeichert, aber kein Fenster bietet sie an, und der
> Druckweg erzwingt „aus“. Hilfslinien erscheinen nie in einem Export.

---

## 3. Welcher Weg wofür

| Situation | Weg |
|---|---|
| Einen Plan verschicken | PDF — es behält die anklickbaren Querverweise |
| Eine Seite in ein Dokument oder eine E-Mail | PNG in der gewünschten Größe |
| Eine Zeichnung an ein anderes CAD-Programm | SVG oder DXF |
| Eine Seite fürs Web über farbigem Hintergrund | SVG mit transparentem Hintergrund |
| Denselben Export jede Woche | die Kommandozeile — siehe **[Kommandozeilenreferenz](cli_reference)** |

---

## 4. Gut zu wissen

- **Das Raster des Editors landet nie in der Ausgabe.** Beim Export ist es
  vorgabemäßig aus, beim Drucken wird es gar nicht angeboten.
- **„Seite an Seitengröße anpassen“ ist vorgabemäßig ein**, eine gedruckte Seite
  wird also skaliert. Für Originalmaßstab ausschalten und mit mehreren Blättern
  rechnen.
- **„Nur Bauteile exportieren“ beschneidet auf die Zeichnung** — richtig für eine
  Abbildung in einem Dokument, falsch für einen Plan, den jemand allein lesen
  muss.
- **Druck- und Bildexporteinstellungen sind getrennt.**
- **Der transparente Hintergrund gilt nur für SVG.**

---

## Siehe auch

- **[Kommandozeilenreferenz](cli_reference)** — dieselben Exporte aus einem Skript
- **[DXF-Import und -Export](dxf)** — zwei unabhängige Funktionen, ein Format
- **[Leiter](conductors-DE)** — die Farben, die diese Exporte berücksichtigen
- **[Benutzerhandbuch](user_manual)** — die Schritt-für-Schritt-Anleitung

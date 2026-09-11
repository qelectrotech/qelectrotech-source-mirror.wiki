# Einstellungsreferenz

*Bearbeiten → Einstellungen* öffnet **fünf** Seiten: Allgemein, Neues
Projekt, Export, Drucken, Tastenkürzel. Das ist die vollständige Liste — es
gibt keine eigene Kategorie „Anzeige" oder „Raster"; diese Einstellungen
liegen unter Allgemein.

Ein zweiter, verwandter Dialog — **Projekteigenschaften** — nutzt eine
dieser Seiten (Neues Projekt/Neues Folio) erneut, um die Vorgaben des
*aktuellen Projekts* statt der Anwendung zu bearbeiten. Siehe §2.

Quelle: `sources/configdialog.cpp` (die Hülle des Dialogs),
`sources/ui/configpage/` (die fünf Seiten),
`QETApp::configureQET()` (wo sie zusammengesetzt werden).

---

## 1. Allgemein

Die umfangreichste Seite, in mehreren Gruppen:

### Sammlungs- und Schriftfeldpfade

Sechs Ordnerauswahlfelder, mit denen sich jede von der App gelesene
Sammlung verlagern lässt: gemeinsame Elemente, Firmenelemente, eigene
Elemente, Firmen-Schriftfeldvorlagen, eigene Schriftfeldvorlagen und eigene
Makros.

> **Genau diese Einstellung steckt hinter einem echten Fehler.** Die
> gemeinsame Sammlung auf einen Pfad ohne abschließenden Schrägstrich zu
> verlagern, brach früher stillschweigend die IEC-81346-Präfixsuche für
> jedes Element (Bugtracker #671) — inzwischen behoben. Funktionieren
> Präfixe nach Benutzung dieses Dialogs plötzlich nicht mehr, liegt das
> daran.

### Oberfläche

- Systemfarben verwenden
- Trackpad-Gesten verwenden
- Herauszoomen über den Folio-Rand hinaus erlauben
- Rundungsrichtlinie für HDPI-Skalierung (ab 0,5 aufrunden, immer
  aufrunden, immer abrunden, ab 0,75 aufrunden, oder gar nicht runden) —
  relevant auf Bildschirmen mit gebrochener Skalierung
- Sprache

### Zustand beim Start

- Raster standardmäßig anzeigen (wirkt erst beim **nächsten** Start, nicht
  sofort)
- Führungslinien standardmäßig anzeigen (ebenso — nächster Start)

### Elementverwaltung

- In das Projekt eingebettete Elemente hervorheben (im Gegensatz zu aus
  einer Sammlung referenzierten)
- Eine Obergrenze, wie viele Primitive die Teileliste des Element-Editors
  darstellt, bevor sie aufgibt — sie zu erhöhen kann den Editor verlangsamen
  oder bei einem sehr komplexen Element zum Absturz bringen

### Elementtexte, unabhängige Texte, andere Texte

Standardschriftgröße und Verhalten für jede dieser drei Kategorien getrennt
— die eigenen dynamischen Textfelder eines Elements, freistehender Text auf
einem Folio, und alles andere.

### Raster und Tastaturbewegung

- Rasterabstand (1–30)
- Schrittweite der Tastatur-Verschiebung (1–30) — wie weit Pfeiltasten eine
  Auswahl bewegen
- Schrittweite mit gehaltener **Alt**-Taste (1–9) — der Feinbewegungs-Modifizierer

---

## 2. Neues Projekt / Neues Folio

**Dieselbe Seite, zwei Namen**, je nachdem, woher man sie öffnet:

| Geöffnet aus | Titel | Bearbeitet |
|---|---|---|
| *Bearbeiten → Einstellungen* | **Neues Projekt** | die Vorgaben, mit denen jedes künftige neue Projekt beginnt |
| Den *Eigenschaften* eines Projekts | **Neues Folio** | die Vorgaben dieses einen Projekts |

Fünf Reiter, und das ist die Seite hinter allem, was der `newdiagrams`-Block
in **[Project XML](project_XML)** dokumentiert:

| Reiter | Legt fest |
|---|---|
| **Folio** | Rahmen (Zeilen/Spalten/Größe) und Schriftfeldvorlage |
| **Leiter** | die Vorgabeeigenschaften, mit denen jeder neue Draht beginnt |
| **Folioverweise** | die Beschriftungsformel für `next_report`/`previous_report`-Elemente — siehe **[Drähte über Seiten hinweg verknüpfen](folio_links-DE)** §4 |
| **Querverweise** | Master-/Slave-Beschriftungsformeln — siehe **[Elemente verknüpfen](element_linking-DE)** |
| **Führungslinien** | die Vorgabe-Ausrichtungslinien |

Diese Seite aus den *Einstellungen* heraus zu ändern (kein Projekt geöffnet)
ändert, womit **neue** Projekte beginnen; es ändert kein bereits geöffnetes
Projekt rückwirkend. Sie aus den *Eigenschaften* eines Projekts heraus zu
ändern, betrifft nur dieses eine Projekt.

---

## 3. Export und Drucken

**Diese beiden Seiten teilen sich dasselbe zugrunde liegende Widget** —
Drucken ist das Export-Widget mit aktiviertem Druckmodus, keine eigene
Implementierung. Beide bieten:

- Ausgabeformat: PNG, JPG, BMP, SVG oder DXF (beim Drucken naturgemäß
  weiter eingeschränkt)
- Das ganze Folio exportieren (Rahmen + Schriftfeld + Inhalt) oder nur die
  Elemente
- Raster zeichnen / Rahmen zeichnen / Schriftfeld zeichnen
- Klemmen zeichnen / Klemmennamen zeichnen — standardmäßig aus, da die
  Klemmenmarkierungen des interaktiven Editors nicht in der Ausgabe
  erscheinen sollen
- Leiterfarben beibehalten
- Nur SVG: transparenter Hintergrund

Das sind dieselben Einstellungen, die der Dialog **Datei → Export** selbst
bietet — diese Seite legt lediglich fest, womit ein *neuer* Export beginnt,
dieselbe Beziehung wie zwischen Neues Projekt/Neues Folio und einem
brandneuen Projekt.

Zu den Genauigkeitsgrenzen des DXF-Formats selbst (was den Export übersteht
und was nicht) siehe **[DXF-Import und -Export](dxf-DE)**.

---

## 4. Tastenkürzel

Eine durchsuch- und filterbare Tabelle jeder registrierten Aktion und ihrer
Tastenkombination, mit einer Schaltfläche **Alle zurücksetzen** und
Zurücksetzen je Tastenkürzel. Der Schnellfilter schränkt ein auf: alle, nur
zugewiesene, nur nicht zugewiesene, oder **nur Konflikte** — der schnelle
Weg, zwei um dieselbe Taste konkurrierende Aktionen zu finden, nachdem man
etwas angepasst hat.

Ein Konflikt wird angezeigt, nicht stillschweigend zugelassen — QET nennt
die andere Aktion, die eine Taste bereits verwendet, die Sie gerade neu
zuweisen wollen.

---

## 5. Was auffallend *nicht* hier ist

- **Kein Auto-Speicher-Intervall je Folio.** QET schreibt im Hintergrund
  eine periodische Absicherungskopie, doch ihr Takt ist keine Einstellung —
  siehe den entsprechenden Hinweis im Benutzerhandbuch.
- **Keine projektweite „Seitengröße"-Einstellung** getrennt von der
  Rahmenkonfiguration im Reiter Folio oben — Zeilen/Spalten/Größe des
  Rahmens *sind* das Seitenlayout.
- **Kein Dunkelmodus-Schalter getrennt von „Systemfarben verwenden".** Das
  Thema folgt dem Betriebssystem, sofern man das nicht abschaltet.

---

Siehe auch: **[Project XML](project_XML)** · **[Elemente verknüpfen](element_linking-DE)** ·
**[Drähte über Seiten hinweg verknüpfen](folio_links-DE)** · **[DXF-Import und -Export](dxf-DE)**

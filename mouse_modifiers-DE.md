# Maustasten-Modifikatoren: Umschalt, Strg und Alt

Eine Taste festzuhalten, während Sie ziehen, ändert, was das Ziehen tut: eine
Form auf ein Quadrat zwingen, ein Objekt vom Raster lösen, aus der Mitte heraus
skalieren, eine Drehung auf 15° rasten lassen oder den Text eines Bauteils statt
des Bauteils verschieben.

Fast nichts davon ist in der Oberfläche sichtbar. Ein paar dieser Tasten stehen
in der Statusleiste, wenn das Ziehen bereits läuft; der Rest ist nirgends
festgehalten. Diese Seite ist die Liste.

> **Für deutsche Oberflächen besonders wichtig.** Genau jene Hinweise in der
> Statusleiste, die diese Tasten erklären würden, sind in `qet_de.ts` als
> *unfinished* markiert und **nicht übersetzt**: Sie erscheinen auf Französisch,
> etwa *„Clic gauche : positionner le coin opposé (Maj = carré, Ctrl = depuis le
> centre + position libre, Ctrl+Maj = carré centré)“*. Dabei ist **Maj** die
> Umschalttaste. Diese Seite sagt, was dort stünde.

**[Steuerung nur per Tastatur](keyboard_control)** ist die Schwesterseite zum
umgekehrten Problem: ganz ohne Maus arbeiten.

Quellen: `sources/diagram.cpp`, `sources/diagramevent/diagrameventaddshape.cpp`,
`sources/qetgraphicsitem/qetshapeitem.cpp`,
`sources/qetgraphicsitem/dynamicelementtextitem.cpp`, `lang/qet_de.ts`.

---

## 1. Die Regel, die die halbe Seite erklärt: Strg heißt „Raster ignorieren“

Strg wird nicht je Werkzeug behandelt. Die Abfrage steckt **in der Rasterfunktion
selbst**, gilt also überall dort, wo eine Position gefangen wird: ein Bauteil
setzen, eine Form zeichnen, ein Objekt ziehen, einen Griff bewegen.

Mit gedrückter Taste runden Positionen auf das nächste **Pixel** statt auf das
Raster. Das ist Feinpositionierung, keine völlige Freiheit — ganze Koordinaten
bleiben es trotzdem.

Zwei Folgen, über die man leicht stolpert:

- Strg **schaltet außerdem die Auswahl um**, wenn Sie ein Objekt *anklicken*.
  Strg+Klick nimmt es in die Auswahl auf oder heraus; Strg während eines
  *Ziehens* löst es vom Raster. Dieselbe Taste, zwei Aufgaben, unterschieden
  danach, ob Sie die Maus bewegt haben.
- **Strg+Umschalt steht nicht zur Verfügung.** Die Seitenansicht reserviert diese
  Kombination für ihren eigenen Moduswechsel.

---

## 2. Verschieben

| Sie ziehen | Ohne Taste | Mit Taste |
|---|---|---|
| Ein Bauteil, ein Bild, eine Form | fängt am Raster | **Strg** — Feinpositionierung |
| Ein freies Textfeld | fängt am Raster | **Strg** — Feinpositionierung |
| Den Text eines Leiters | fängt am Raster | **Strg** — Feinpositionierung |
| **Den Text eines Bauteils** (Beschriftung, Querverweis, Informationsfeld) | verschiebt **das ganze Bauteil** | **Umschalt** — verschiebt nur den Text, das Bauteil bleibt stehen |
| Eine Gruppe von Bauteiltexten | fängt am Raster | **Strg** — Feinpositionierung |

Die Umschalt-Zeile ist die, nach der am häufigsten gefragt wird: Die
Beschriftung eines Bauteils anzuklicken und zu ziehen verschiebt das Bauteil,
weil die Beschriftung das Ereignis an ihr übergeordnetes Objekt weiterreicht.
Halten Sie beim Drücken **Umschalt**, und die Beschriftung bewegt sich allein.

> **Hinweis.** Der Text eines Bauteils ist das einzige Objekt auf der Seite, das
> beim Ziehen nicht am Raster fängt; er rückt in Einzelschritten. Das wird in
> [PR #927](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/927)
> geändert; bis dahin landen Beschriftungen neben dem Raster.

---

## 3. Eine Form zeichnen

Beim Aufziehen eines Rechtecks oder einer Ellipse:

| Taste | Ergebnis |
|---|---|
| *keine* | von Ecke zu Ecke, am Raster |
| **Umschalt** | ein exaktes Quadrat bzw. ein Kreis — die längere Seite gewinnt |
| **Strg** | **aus der Mitte heraus** gezeichnet, und ohne Raster |
| **Strg+Umschalt** | ein zentriertes Quadrat bzw. ein Kreis |

Umschalt wirkt nicht auf Linien, Polygone und Pfade, nur auf Rechtecke und
Ellipsen.

Ob eine Form aus der Mitte wächst, wird **beim ersten Klick** entschieden und
während des Ziehens nicht erneut geprüft. Strg zwischendurch loszulassen holt
die Form nicht zur Eckvariante zurück — absichtlich, damit eine müde Hand keine
bereits getroffene Entscheidung aufhebt.

---

## 4. Umformen: skalieren, drehen, neigen

| Griff | Taste | Ergebnis |
|---|---|---|
| Skalieren | **Strg** | symmetrisch aus der Mitte statt von der Gegenecke |
| Skalieren | **Umschalt** | Seitenverhältnis halten — bei einem Bild sein **ursprüngliches**, kein erzwungenes Quadrat |
| Eckgriff (Formen) | **Alt** | löst diese Ecke heraus: Rechteck oder Ellipse werden zu einem frei formbaren Polygon. Kantengriffe ignorieren Alt |
| Drehen | **Umschalt** | rastet den Winkel in 15°-Schritten |
| Neigen | **Umschalt** | rastet die Neigung in 15°-Schritten |
| Bogenanfang/-ende | **Umschalt** | rastet den Bogenwinkel in 15°-Schritten |
| Pfadknoten (Knotenbearbeitung) | **Alt** | gibt dem Knoten symmetrische Kurvengriffe |
| Kurvengriff | **Alt** | bricht die Symmetrie: der Knoten wird zur Ecke, statt den gegenüberliegenden Griff zu spiegeln |

Strg löst auch hier vom Raster, wie überall sonst.

---

## 5. Auswählen

| Aktion | Ergebnis |
|---|---|
| **Strg**+Klick auf Objekt oder Leiter | nimmt es in die Auswahl auf oder heraus |
| Ziehen im Leeren | Gummiband-Auswahl, Bauteiltexte eingeschlossen |
| **Tab** / **Umschalt+Tab** | zum nächsten / vorigen Objekt, ohne Maus |

---

## 6. Mit den Pfeiltasten verschieben

Bei vorhandener Auswahl und ohne laufende Textbearbeitung:

| Tasten | Verschieben um |
|---|---|
| Pfeiltasten | das Bewegungsraster — standardmäßig 10 Einheiten |
| **Alt**+Pfeiltasten | das Feinraster — standardmäßig 1 Einheit |
| **Strg**+Pfeiltasten | nichts bewegt sich; richtet eine markierte Textgruppe aus |

Beide Raster sind unter **[Einstellungen → Allgemein](preferences)** einstellbar,
unabhängig von dem, an dem die Maus fängt.

---

## 7. Ansicht und Navigation

| Aktion | Ergebnis |
|---|---|
| **Strg**+Mausrad | vergrößern und verkleinern (Gesten-/Touchpad-Modus) |
| **Strg**+**+** / **Strg**+**−** | vergrößern und verkleinern |
| **Strg**+Mausrad über den Seitenreitern | Seite wechseln |

---

## 8. Etwas Begonnenes abbrechen

Sobald ein Werkzeug gewählt ist — ein Bauteil, eine Form, eine Vorlage, ein
Einfügen — läuft ein Absetzen und folgt dem Zeiger, bis Sie es beenden.

| Taste | Ergebnis |
|---|---|
| **Linksklick** | setzt ab |
| **Rechtsklick** | bricht ab. Das Kontextmenü der Seite ist währenddessen abgeschaltet, daher bricht der Rechtsklick ab, statt ein Menü zu öffnen |
| **Esc** | bricht ab, ab Beginn des Absetzens |

> Das **Text**-Werkzeug ist die Ausnahme: weder Esc noch Rechtsklick brechen es
> ab, und der nächste Klick setzt ein Textfeld, das Sie vielleicht nicht wollten.
> Behoben in
> [PR #928](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/928);
> bis dahin hilft nur, ein anderes Werkzeug zu wählen.

---

## 9. Im Bauteil-Editor

Der Bauteil-Editor folgt derselben Regel **Strg = Raster ignorieren** für Teile,
Texte und Griffe und derselben Regel **Umschalt = 15°-Schritte** beim Drehen. Er
hat eigene Rastereinstellungen, getrennt von denen des Schaltplans.

---

## 10. Was überrascht

- **Strg+Klick und Strg+Ziehen** tun Verschiedenes, siehe oben.
- **Strg+Umschalt ist reserviert** und lässt sich nicht frei kombinieren.
- **Umschalt auf dem Text eines Bauteils** ist die einzige Möglichkeit, eine
  Beschriftung ohne ihr Bauteil zu verschieben — einen Menüeintrag dafür gibt es
  nicht.
- **Alt auf einer Formecke ist nützlich destruktiv**: die Umwandlung in ein
  Polygon ist eine echte Änderung am Objekt, keine vorübergehende Ansicht.

---

## Siehe auch

- **[Steuerung nur per Tastatur](keyboard_control)** — ohne Maus arbeiten
- **[Einstellungen](preferences)** — Raster- und Bewegungseinstellungen
- **[Vorlagen](templates-DE)** — die per Ziehen abgesetzt werden, und nur so
- **[Leiter](conductors-DE)** — die Eigenschaften der Drähte

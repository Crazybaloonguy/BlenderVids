# Blender 5.2 – Übung 02b: Subdivision Surface, Normals, 3 Wege für Löcher & Boolean-Workflow

- **Quelle:** `D:\BlenderVids\Video_2026-10-13_16-44-15.mp4`
- **Videodauer:** `01:57:31` (inkl. ca. 21 Minuten Pause von `[00:31:19]` bis `[00:52:14]`)
- **Erkannte Software-Version:** **Blender 5.2.0 LTS** (Fortsetzung von `uebung-001.blend`)
- **Ziel des Teils:** Die mittlere Bohrung sauber mit *Subdivision Surface* und *Creases* glätten, Flächen-Normalen mit *Backface Culling* prüfen, Vor-/Nachteile von *NGons vs. Quads* verstehen und anschließend **zwei weitere parametrische Wege für Löcher** (*Bevel-Modifier* und *Boolean-Modifier*) auf die gesamte 5-Loch-Strebe anwenden.

> [!NOTE]
> **Einordnung im Kurs:** Bis `[00:31:19]` wird das handmodellierte erste Loch aus Video 2a mit *Subdivision Surface* verfeinert und die Topologie besprochen. Von `[00:31:19]` bis `[00:52:14]` ist Pause. Ab `[00:52:14]` entstehen die restlichen 4 Löcher über zwei alternative Workflows (*Bevel + SubD* und *Boolean*), gefolgt von Skalier-Tricks (`S + Shift + Z`) und einem Ausblick auf *Geometry Nodes* nächste Woche.

---

## Inhaltsverzeichnis

1. [Subdivision Surface & „Mean Crease“ verstehen (`[00:00:02]`)](#1-subdivision-surface--mean-crease-verstehen-000002)
2. [Normalen-Falle beim Zylinderloch & „Backface Culling“ (`[00:06:57]`)](#2-normalen-falle-beim-zylinderloch--backface-culling-000657)
3. [Nahtstellen prüfen, „Smooth by Angle“ & „NGons vs. Quads“ (`[00:15:52]`)](#3-nahtstellen-prüfen-smooth-by-angle--ngons-vs-quads-001552)
4. [Nach der Pause: Ansicht ausrichten & Transform Orientations (`[00:52:14]`)](#4-nach-der-pause-ansicht-ausrichten--transform-orientations-005214)
5. [Loch-Methode 2: Bohrung über Bevel-Modifier & Quadrate (`[01:05:14]`)](#5-loch-methode-2-bohrung-über-bevel-modifier--quadrate-010514)
6. [„Clamp Overlap“, „Bevel Weight 0.7“ & „Limited Dissolve“ (`[01:17:50]`)](#6-clamp-overlap-bevel-weight-07--limited-dissolve-011750)
7. [Loch-Methode 3: Boolean-Modifier mit eigenem Zylinder (`[01:26:19]`)](#7-loch-methode-3-boolean-modifier-mit-eigenem-zylinder-012619)
8. [Alle 3 Loch-Methoden im Vergleich & nachträglich Skalieren (`[01:38:56]`)](#8-alle-3-loch-methoden-im-vergleich--nachträglich-skalieren-013856)
9. [Realistische Kanten-Bevels & Ausblick auf Geometry Nodes (`[01:48:56]`)](#9-realistische-kanten-bevels--ausblick-auf-geometry-nodes-014856)
10. [Shortcut- & Parameter-Cheat-Sheet](#10-shortcut---parameter-cheat-sheet)

---

## 1. Subdivision Surface & „Mean Crease“ verstehen (`[00:00:02]`)

Wenn du im **Object Mode** unter **Properties → Modifiers** (*Schraubenschlüssel-Symbol*) auf das Viertel-Bauteil einen **Subdivision Surface**-Modifier (*Add Modifier → Generate → Subdivision Surface*, Methode *Catmull-Clark*) unterhalb von *Bevel* und *Mirror* legst, zieht Blender zunächst **alle** Kanten des Objekts rund – weil jede Kante standardmäßig `Mean Crease = 0.00` hat, fällt die Strebe zu einer organischen Blase zusammen (`[00:00:14]`).

![Subdivision Surface ohne Crease](screenshots/01_subdivision_ohne_crease.jpg)

Damit nur das Loch rund unterteilt wird, während die Außenkanten scharf bleiben:

1. `[00:00:56]` Im 3D Viewport mit `Tab` in den **Edit Mode** wechseln und mit `N` das rechte Sidebar-Panel (**Reiter: Item**) öffnen.
2. `[00:01:50]` Im Gegensatz zum *Bevel*-Modifier nutzt *Subdivision Surface* nicht *Mean Bevel Weight*, sondern **Mean Crease** (Kantenschärfe/Falte von `0.00` = komplett rund bis `1.00` = absolut scharf, `[00:05:15]`).
3. `[00:02:32]` **Exakte Auswahl & Wert setzen:**
   - **Variante A (Kanten):** In **Edge Select (`2`)** per `Linksklick` + `Shift + Linksklick` (bzw. `Alt + Linksklick` für Edge Loops) alle **äußeren Randkanten der Ober- und Unterseite** markieren (*nicht* die senkrechten/inneren Kanten der Mittelbohrung).
   - **Variante B (Flächen, schneller, `[00:02:53]`):** In **Face Select (`3`)** per `Linksklick` + `Shift + Linksklick` die große **Oberfläche** und die **Unterfläche** (alle ebenen Außenflächen, *ohne* die 4 inneren Zylinder-Lochwand-Faces) markieren – Blender wendet den Wert automatisch auf alle umschließenden Kanten an.
   - **Klickfolge:** Im Sidebar-Panel (`N`) → **Item → Edges Data → Mean Crease** anklicken, `1` eintippen und `Enter` drücken (alternativ Shortcut `Shift + E` → `1` → `Enter`).
   - **Erwartetes Ergebnis:** Die Außenkanten leuchten pink (Crease-Anzeige) und bleiben kantig/formstabil, während ausschließlich die unmarkierte Mittelbohrung fein rund unterteilt wird. Unter **Properties → Modifiers → Subdivision** steuerst du über **Levels Viewport** (`1` bis `3`, **Render:** `2`, *Optimal Display* aktiv) die Feinheit der Rundung (`[00:06:22]`).

![Mean Crease 1.0 auf Außenkanten](screenshots/02_mean_crease_1_rundung.jpg)

---

## 2. Normalen-Falle beim Zylinderloch & „Backface Culling“ (`[00:06:57]`)

Obwohl alle Punkte per *Merge by Distance* verbunden sind (`Removed 0 vertices`, `[00:07:14]`), verzieht der *Subdivision Surface*-Modifier das Loch zunächst unsauber (`[00:07:08]`).

### Ursache (`[00:09:09]`)

Ein neu erstellter Zylinder richtet seine Flächen-Normalen nach **außen** (weil man ihn normalerweise von außen betrachtet). Da wir hier aber die **Innenseite** des Zylinders als Lochwand verwenden, zeigen die 4 Loch-Faces nach „innen“ ins Material statt in das Loch hinein (`[00:09:41]`–`[00:10:15]`).

1. `[00:10:35]` **Modus / Auswahl / Klickfolge:** Im **Edit Mode (`Tab`)** (optional oben rechts im **Viewport Overlays**-Popover → **Normals → Display Normals (Face)** einschalten, um die Ausrichtung als blaue Linien zu sehen) mit **`A`** das gesamte Viertel-Mesh markieren und **`Shift + N`** drücken (oder Menü **Mesh → Normals → Recalculate Outside**; im Panel unten links bleibt *Inside* deaktiviert).
   - **Erwartetes Ergebnis:** Alle blauen Normalen-Linien der 4 Lochwand-Faces zeigen nun direkt ins offene Lochzentrum statt ins Material, und der *Subdivision Surface*-Modifier rundet die Bohrung sauber ohne Beulen ab (`[00:10:50]`).

![Korrigierte Normals und sauberes Subdivision-Loch](screenshots/04_normals_recalculate_subd_ok.jpg)

### Profi-Werkzeug zur Kontrolle: Backface Culling (`[00:12:42]`)

1. `[00:12:52]` **UI-Ort / Klickfolge:** Oben rechts im **3D-Viewport-Header** (im *Solid*-Shading-Modus, direkt rechts neben den 4 Shading-Kugeln) auf den kleinen **Pfeil** für das **Viewport Shading**-Dropdown klicken und unter **Options** die Checkbox **Backface Culling** aktivieren.
2. `[00:13:23]` **Erwartetes Ergebnis:** Alle Flächen, deren Rückseite zur Kamera zeigt, werden **durchsichtig** dargestellt – falsch herum orientierte Faces entlarvst du sofort, weil du an dieser Stelle direkt durch das Objekt hindurchsehen kannst.
   - *Hinweis (`[00:14:46]`):* Zum Weiter-Modellieren **Backface Culling** im *Viewport Shading*-Dropdown wieder deaktivieren, weil durchsichtige Rückseiten beim Auswählen irritieren. Um gezielt einzelne fehlerhafte Flächen umzudrehen: Im **Edit Mode (`Tab`)** → **Face Select (`3`)** nur die **4 invertierten Lochwand-Faces** per `Linksklick` + `Shift + Linksklick` auswählen und **`Alt + N` → Flip** (oder Menü **Mesh → Normals → Flip**, `[00:14:57]`) ausführen.

![Backface Culling macht invertierte Faces transparent](screenshots/05_backface_culling_sichtbar.jpg)

---

## 3. Nahtstellen prüfen, „Smooth by Angle“ & „NGons vs. Quads“ (`[00:15:52]`)

### Spiegelnaht & Smoothing prüfen (`[00:15:52]`)

- `[00:16:04]` **Nahtstellen-Koordinaten prüfen:** Im **Edit Mode (`Tab`)** → **Vertex Select (`1`)** und geöffnetem Sidebar-Panel (`N` → **Item → Transform**) die Rand-Vertices direkt auf den Symmetrieachsen einzeln per `Linksklick` prüfen (`[00:16:18]`–`[00:17:51]`):
  - Jeder Rand-Vertex auf der vertikalen Spiegelachse muss exakt **`X = 0 cm`** haben (bei Abweichung im Feld `X` direkt `0` + `Enter` eingeben).
  - Jeder Rand-Vertex auf der horizontalen Spiegelachse muss exakt **`Y = 0 cm`** haben (bei Abweichung im Feld `Y` direkt `0` + `Enter` eingeben).
  - Unter **Properties → Modifiers → Mirror** prüfen, dass **Axis: `X` und `Y`** aktiv sind und **Merge** angehakt ist mit **`0.01 cm`** (`[00:18:25]`; nicht zu groß wählen, sonst verschmelzen nahe Lochpunkte). *Ergebnis:* Kleine Zacken („Nasen“) an der Spiegelnaht verschwinden vollständig.
- `[00:19:30]` **Shading per Winkel glätten:** Im **Object Mode (`Tab`)** per `Rechtsklick` → **Shade Auto Smooth** aktivieren (bzw. unter **Properties → Modifiers → Smooth by Angle** prüfen). Der Modifier glättet Übergänge unterhalb des Schwellwerts (`Angle = 30°`, wie in den runden Lochwänden), lässt aber harte `90°`-Außenkanten scharf (`[00:20:00]`).

![Smooth by Angle und Prüfung der Spiegelnaht](screenshots/06_smooth_by_angle_und_naht.jpg)

### Exkurs: NGons, Quads und Tris (`[00:24:36]`)

- **Tris (3 Eckpunkte):** Die kleinste Einheit, in die Grafikkarten jedes 3D-Modell beim Rendern zerlegen (`[00:28:39]`).
- **Quads (4 Eckpunkte):** Standard für saubere Topologie und Deformationen/Animationen, weil sich jedes Viereck eindeutig in 2 Dreiecke teilen lässt (`[00:29:41]`–`[00:30:48]`).
- **NGons (5+ Eckpunkte, hier z. B. 8 Punkte auf der Oberseite):** Sparen Klicks und halten flache CAD-ähnliche Flächen übersichtlich, können bei unebenen Flächen oder starkem Subdivision aber Shading-Artefakte erzeugen (`[00:25:05]`–`[00:28:51]`). Für unsere plane Metallstrebe sind sie unkritisch (`[00:30:50]`).

![Topologie-Überblick: 8-Punkt-NGon vs. Quads](screenshots/07_ngon_quad_tris_erklaerung.jpg)

---

## 4. Nach der Pause: Ansicht ausrichten & Transform Orientations (`[00:52:14]`)

Nach der Pause (`[00:31:19]`–`[00:52:14]`) wird der Bereich für das zweite Loch freigeschnitten (`[00:53:47]`–`[00:54:21]`):
- **Modus / Ansicht:** Im **Edit Mode (`Tab`)** mit `Numpad 7` in die **Top Orthographic**-Ansicht wechseln und oben rechts im Viewport-Header **Toggle X-Ray (`Alt + Z`)** aktivieren (damit beide Seiten sichtbar bleiben).
- **Klickfolge:** **`K`** (Knife-Tool) → auf der oberen Längskante links vom ersten Loch **`Linksklick`** → **`A`** (Winkelrastung aktiv) + **`C`** (*Cut Through*, schneidet Ober- & Unterseite gleichzeitig durch) → senkrecht nach unten bis auf die Mittelachse ziehen → **`Linksklick`** → weiter links einen zweiten senkrechten Schnitt auf gleiche Weise setzen → **`Enter`** zum Bestätigen.
- **Erwartetes Ergebnis:** Zwei parallele, durchgehende Schnittkanten teilen auf Ober- und Unterseite den Arbeitsbereich für das nächste Loch ab.

![Knife-Schnitte für das zweite Loch](screenshots/08_zweites_loch_knife_schnitte.jpg)

Falls du bei schräg liegenden Bauteilen nicht mehr einfach entlang der globalen `X/Y/Z`-Achsen arbeiten kannst, zeigt der Kurs zwei nützliche Hilfsmittel (`[00:58:25]`):

1. **Ansicht auf ein Face ausrichten (`[00:58:38]`):** Im **Edit Mode (`Tab`)** → **Face Select (`3`)** die gewünschte Fläche per `Linksklick` auf ihren Mittelpunkt markieren und oben links im Viewport-Menü **View → Align View → Align View to Active → Top** (Shortcut **`Shift + Numpad 7`**) wählen.
   - **Erwartetes Ergebnis & Achtung (`[01:00:39]`):** Die Kamera blickt nun exakt senkrecht auf diese Fläche. Sobald du danach mit der mittleren Maustaste (`MMB`) die Kamera drehst, geht diese Ausrichtung wieder verloren (über **View → Perspective/Orthographic** bzw. `Numpad 5` kehrst du bei Bedarf zur Perspektive zurück).
2. **Transform Orientation umschalten (`[00:59:31]`):** Oben mittig im **3D-Viewport-Header** über das **Transform Orientation**-Dropdown (oder schnell per **`,` (Komma)**-Pie-Menu, `[01:05:50]`) wechselst du die Transformationsachsen:
   - **Global (`Komma → 4`, `[01:05:58]`):** Weltachsen `X/Y/Z` (für das normale Weiterarbeiten unbedingt wieder zurückstellen!).
   - **Normal (`Komma → 2` bzw. Klick auf *Normal*, `[00:59:44]`):** `Z` zeigt immer senkrecht aus der ausgewählten Fläche heraus (`G → Z` verschiebt entlang der Flächennormale).
   - **View (`Komma → 8` bzw. Klick auf *View*, `[01:00:58]`):** `X` ist immer rechts/links und `Y` oben/unten bezogen auf deinen aktuellen Bildschirm.

![Align View und Transform Orientation](screenshots/09_align_view_active_transform_normal.jpg)

---

## 5. Loch-Methode 2: Bohrung über Bevel-Modifier & Quadrate (`[01:05:14]`)

Statt einen fertigen Zylinder einzufügen, lässt sich ein parametrisch anpassbares Loch auch direkt durch zwei ausgeschnittene Quadrate und den bestehenden **Bevel-Modifier** erzeugen (`[01:05:21]`):

1. `[01:05:33]` **Erste Schnittkante auf `0.35 cm` Abstand ausrichten:**
   - **Modus / Vorbereitung:** Im **Edit Mode (`Tab`)** in **Top Orthographic (`Numpad 7`)** mit aktiviertem **Toggle X-Ray (`Alt + Z`)** sicherstellen, dass **Transform Orientation** auf **Global** steht (**`Komma → 4`**). Im Viewport-Header oben mittig **Vertex Snapping** aktivieren (Snap-Dropdown → **Vertex**, Magnet-Icon per **`Shift + Tab`** einschalten).
   - **Auswahl & Klickfolge:** In **Edge Select (`2`)** (oder **Vertex Select (`1`)** per Box-Select `B` im X-Ray) alle Kanten der ersten Knife-Schnittschleife (Ober- + Unterseite + Seitenkante) markieren → **`G → Y`** → Maus auf den Rand-Vertex der benachbarten Schnitt-/Referenzkante ziehen bis sie einsnappt → `Linksklick` → erneut **`G → Y` → `0.35`** (bzw. `-0.35` je nach Achsenrichtung) → **`Enter`** (`[01:07:35]`).
2. `[01:07:50]`–`[01:09:40]` **Zweiten Querschnitt & Längsschnitt auf `0.35 cm` setzen:**
   - Die zweite Querschnitt-Schleife ebenfalls markieren, auf die neue Schnittkante snappen und per **`G → Y` → `0.35` → `Enter`** verschieben (Abstand zur Mitte links & rechts jeweils `0.35 cm`).
   - Mit **`K`** (Knife) auf die äußere Querkante klicken → **`A`** (Winkelrastung) + **`C`** (*Cut Through* durch Ober- & Unterseite) drücken → waagerecht bis über die andere Querkante schneiden → `Linksklick` → **`Enter`**.
   - Die neue waagerechte Längsschnitt-Schleife (oben & unten im X-Ray markiert) mit aktivem Vertex-Snapping per **`G → X`** exakt auf die Spiegelachse (`X = 0`) snappen → `Linksklick` → danach per **`G → X` → `0.35` → `Enter`** um `0.35 cm` in das Viertel-Mesh verschieben (`[01:10:20]`).
   - **Erwartetes Ergebnis:** Direkt an der Spiegelachse entstehen zwei exakt bemaßte **`0.35 cm × 0.35 cm`-Quadrate** auf Ober- und Unterseite.
3. `[01:10:29]` **Quadrate öffnen & Lochwand sauber schließen:**
   - **X-Ray (`Alt + Z`)** ausschalten und in **Face Select (`3`)** wechseln → die **beiden `0.35 cm`-Quadrate oben** sowie die **beiden entsprechenden Quadrate unten** per `Linksklick` + `Shift + Linksklick` markieren → **`X` → Faces** (löscht die 4 Flächen).
   - In **Edge Select (`2`)** die offenen Randkanten der entstandenen Loch-Aussparung (obere und untere Randkante jeder offenen Seitenwand) auswählen und **`F`** drücken, um die senkrechte Lochwand als saubere Quads zu schließen (`[01:12:15]`).
   - Mit **`A`** alles auswählen → **`Shift + N`** (*Recalculate Outside*, `[01:12:36]`) → **`M` → By Distance** (`[01:12:52]`, `Removed 0 vertices`).

![Zwei 0,35-cm-Quadrate für das Loch](screenshots/10_zwei_quadrate_fuer_bevel_loch.jpg)

4. `[01:13:30]` **Crease & Bevel Weight zuweisen:**
   - **Modus / UI-Ort:** Im **Edit Mode (`Tab`)** → **Edge Select (`2`)**, Sidebar (`N`) → **Item → Edges Data**.
   - **Exakte Auswahl & Klickfolge:**
     - *(Nur falls Subdivision Surface aktiv ist):* Die neuen **waagerechten (liegenden) Kanten** des Ausschnitts auf Ober- und Unterseite per `Linksklick` + `Shift + Linksklick` markieren und **Mean Crease** auf **`1.00`** setzen.
     - Die **senkrechten Eckkanten** des rechteckigen Ausschnitts (im Viertel-Mesh die 2 äußeren senkrechten Eckkanten, gespiegelt zu 4 Ecken) per `Linksklick` + `Shift + Linksklick` markieren und **Edges Data → Mean Bevel Weight** zuweisen (`[01:14:07]`, zunächst `1.00`, im nächsten Abschnitt auf **`0.70`** feinabgestimmt).
   - **Erwartetes Ergebnis & Stack-Warnung (`[01:14:52]`–`[01:16:30]`):** Der *Bevel*-Modifier rundet die senkrechten Ecken zu einem Loch aus. Die Kombination aus *Bevel-Modifier* und *Subdivision Surface* auf demselben Objekt beißt sich jedoch, weil *Subdivision* die frisch erzeugten Bevel-Kanten ohne eigenen Crease wellig verformt. Für saubere Bevel-Löcher empfiehlt sich der Stack **Bevel → Mirror → Smooth by Angle** (ohne *Subdivision*).

![Loch durch Bevel Weight und Subdivision Surface](screenshots/11_bevel_loch_und_subd_ergebnis.jpg)

---

## 6. „Clamp Overlap“, „Bevel Weight 0.7“ & „Limited Dissolve“ (`[01:17:50]`)

### Warum rundet sich das äußere Bauteilende plötzlich auf `0.35 cm` statt `0.5 cm` ab? (`[01:17:50]`)

Im **Bevel**-Modifier ist unter *Geometry* standardmäßig **Clamp Overlap** aktiv (`[01:18:19]`). Da das neue quadratische Loch nur `0.35 cm` Platz bis zur Kante lässt, begrenzt *Clamp Overlap* den Radius sicherheitshalber, bevor sich Geometrie überlappen und kaputtgehen kann (`[01:18:25]`–`[01:18:49]`).

![Clamp Overlap begrenzt den Bevel-Radius](screenshots/12_clamp_overlap_problem.jpg)

### Lösung über das richtige Bevel Weight (`[01:19:15]`)

- **Modus / UI-Ort:** Im **Edit Mode (`Tab`)** → **Edge Select (`2`)**, Sidebar (`N`) → **Item → Edges Data**.
- **Exakte Auswahl & Klickfolge:** Ausschließlich die **senkrechten Eckkanten des neuen Lochs** (im Viertel-Bauteil die äußeren 2 senkrechten Eckkanten bei `X = 0.35 cm`) per `Linksklick` + `Shift + Linksklick` markieren → im Feld **Mean Bevel Weight** den Wert **`0.70`** eingeben (`0.35 cm / 0.50 cm = 0.70`, `[01:19:47]`) → `Enter`. (Die Außenkanten der Strebe behalten `Bevel Weight = 1.00`.)
- **Erwartetes Ergebnis:** Da das Loch nur noch `0.70 × 0.5 cm = 0.35 cm` Radius anfordert, greift *Clamp Overlap* nicht mehr ein – das Loch wird ein exakter `0.35 cm`-Radius (`0.7 cm` Durchmesser) und das Bauteilende behält seine vollen `0.5 cm` Außenradius.
- *Noch schneller (`[01:24:25]`):* Statt das Loch durch die Mittelachse zu teilen, reicht oft auch **ein einziger** Schnitt bzw. ein direktes `0.7 cm × 0.7 cm`-Quadrat auf der Fläche mit `Mean Bevel Weight = 0.70` an den 4 senkrechten Eckkanten.

![Bevel Weight auf 0.7 für abgestimmte Radien](screenshots/13_bevel_weight_07_und_07_durchmesser.jpg)

### Überflüssige Schnittkanten aufräumen mit „Limited Dissolve“ (`[01:23:55]`)

1. `[01:23:55]` **Modus / Auswahl / Klickfolge:** Im **Edit Mode (`Tab`)** → **Edge Select (`2`)** die überflüssigen Hilfskanten rund um das Quadrat per `Linksklick` + `Shift + Linksklick` auswählen (oder mit `A` alle planaren Kanten markieren) → **`X`** drücken → **Limited Dissolve** (Shortcut **`X` → `L`** bzw. **Mesh → Delete → Limited Dissolve**) wählen.
   - **Erwartetes Ergebnis / Warum statt `X → Edges`?** `Limited Dissolve` löst ausschließlich Kanten innerhalb derselben Ebene auf, wandelt die Hilfsflächen wieder in saubere **NGons** um und erhält die geschlossene Außen- und Lochform, ohne Löcher ins Mesh zu reißen (`[01:24:06]`).

![Limited Dissolve räumt Hilfskanten auf](screenshots/14_limited_dissolve_x_l.jpg)

---

## 7. Loch-Methode 3: Boolean-Modifier mit eigenem Zylinder (`[01:26:19]`)

Als dritte – besonders flexible – Methode nutzt der Kurs im **Object Mode** den **Boolean-Modifier** (`[01:26:23]`):

1. `[01:26:34]` **Cutter-Zylinder anlegen (Object Mode):**
   - **Klickfolge:** **`Shift + A` → Mesh → Cylinder** → sofort unten links das **Add Cylinder**-Panel aufklappen (vor dem nächsten Klick) und folgende Werte eintragen: **`Vertices: 32`**, **`Radius: 0.35 cm`**, **`Depth: 0.2 cm`** (statt `0.1 cm`), **`Location Z: 0.05 cm`** (`[01:26:55]`–`[01:27:17]`).
   - **Warum `Depth = 0.2 cm`?** Der Schnittzylinder ragt oben und unten bewusst `0.05 cm` über die `0.1 cm` dicke Strebe hinaus, da Boolean-Solver bei exakt bündigen Flächen (*Coplanar Faces*) oft Rechenfehler werfen (`[01:30:41]`–`[01:31:02]`).
2. `[01:27:29]` **Glätten, positionieren & ausblenden:** Den ausgewählten `Cylinder` per `Rechtsklick` → **Shade Auto Smooth** glätten, mit **`G → Y`** an die äußere Lochposition schieben (`Linksklick` zum Bestätigen) und im **Outliner** (oben rechts) über das **Auge-Symbol** (*Hide in Viewport* / Shortcut `H`) ausblenden, sobald er im Boolean verknüpft ist.
3. `[01:27:54]` **Boolean-Modifier einrichten:** Im **Object Mode** die **Lochstrebe (`Cube`)** per `Linksklick` auswählen → **Properties → Modifiers** (*Schraubenschlüssel-Symbol*) → **Add Modifier → Generate → Boolean** (`[01:28:03]`):

![Boolean-Modifier hinzufügen](screenshots/15_boolean_modifier_zylinder.jpg)

   - **Operation:** **`Difference`** (zieht den Zylinder von der Strebe ab).
   - **Operand Type / Object:** **`Object`**, dann über die **Pipette** (oder das Dropdown) **`Cylinder`** wählen (`[01:28:43]`).
   - **Reihenfolge im Stack (`[01:34:07]`):** Den **Boolean-Modifier** an seinem **6-Punkte-Griff** rechts im Header nach oben ziehen, sodass er **über dem `Mirror`-Modifier** steht (Reihenfolge: `Bevel` → `Boolean` → `Mirror` → `Smooth by Angle`). *Ergebnis:* Das geschnittene Außenloch wird automatisch auf die Gegenseite gespiegelt (5 Löcher statt 4!).
   - **Solver & Solver Options (`[01:29:23]`–`[01:35:43]`):** **Solver** auf **`Exact`** stellen → Bereich **Solver Options** aufklappen → **`Self Intersection`** und **`Hole Tolerant`** anhaken, damit alle Schnittkanten im Mirror-Stack sauber und mit geschlossenen Lochwänden berechnet werden. *(Alternativen: `Float` ist schnell, scheitert aber oft bei koplanaren Flächen; `Manifold` ist extrem schnell bei sauberen geschlossenen Meshes, `[01:29:43]`.)*

![Boolean vor Mirror und Solver-Optionen](screenshots/16_boolean_solver_und_reihenfolge.jpg)

### Vorteil: Cutter jederzeit durch höher aufgelösten Zylinder ersetzen (`[01:36:27]`)

1. `[01:37:22]` Im **Object Mode** den alten `Cylinder` im **Outliner** über das **Auge-Symbol** kurz einblenden, per `Linksklick` auswählen und **`Shift + S` → Cursor to Selected** (`2`) drücken, damit der **3D-Cursor** exakt im Lochmittelpunkt sitzt.
2. `[01:37:35]` Mit **`Shift + A` → Mesh → Cylinder** am 3D-Cursor einen neuen **`Cylinder.001`** anlegen, im **Add Cylinder**-Panel unten links **`Vertices: 64`** (statt `32`), **`Radius: 0.35 cm`**, **`Depth: 0.2 cm`** einstellen und per `Rechtsklick` → **Shade Auto Smooth** glätten.
3. `[01:38:21]` Beide Zylinder im **Outliner** über das **Auge-Symbol** (`H`) ausblenden, die Strebe (`Cube`) markieren und in **Properties → Modifiers → Boolean** das Feld **Object** von `Cylinder` auf **`Cylinder.001`** umstellen.
   - **Erwartetes Ergebnis:** Die beiden äußeren Löcher werden sofort deutlich feiner/runder mit 64 Segmenten dargestellt, ohne das Grund-Mesh der Strebe anzufassen.

![Alle 3 Loch-Methoden im direkten Vergleich](screenshots/17_boolean_64_segmente_vergleich.jpg)

---

## 8. Alle 3 Loch-Methoden im Vergleich & nachträglich Skalieren (`[01:38:56]`)

### Die 3 Methoden im Überblick (`[01:39:00]`–`[01:39:37]`)

1. **Zylinder direkt ins Mesh eingearbeitet (Mitte):** Beste Kontrolle über Topologie/Subdivision, aber Auflösung (`16` Vertices) ist fest eingebacken.
2. **Quadrat + Bevel-Modifier (rechts/links):** Rundungs-Segmente bleiben über den *Bevel*-Modifier parametrisch verstellbar, kollidiert aber leichter mit *Clamp Overlap* oder *Subdivision*.
3. **Boolean-Modifier mit separatem Zylinder (ganz außen):** Sehr sauber und jederzeit durch einen anderen Cutter (z. B. 64 Segmente) austauschbar, reagiert aber empfindlicher auf *Solver*-Einstellungen und Reihenfolge im Stack.

### Löcher nachträglich exakt auf `0.5 cm` Durchmesser skalieren (`[01:39:50]`)

1. `[01:41:28]` **3D-Cursor & Pivot Point vorbereiten:** Den **3D-Cursor** über **`Shift + S` → Cursor to World Origin** (`1`) oder im Sidebar (`N` → **View → 3D Cursor → Location**) auf **`X = 0, Y = 0, Z = 0.05 cm`** (Lochzentrum) setzen und oben mittig im **3D-Viewport-Header** den **Transform Pivot Point** von *Median Point* auf **3D Cursor** umstellen (`[01:41:28]`).
2. `[01:42:29]` **Skalieren ohne Z-Verzerrung:** Im **Edit Mode (`Tab`)** → **Vertex Select (`1`)** (oder **Edge Select (`2`)**) alle Rand-Vertices/Kanten des Lochs (oben & unten) markieren und **`S` → `Shift + Z`** drücken → Maus ziehen → `Linksklick`/`Enter`.
   - *Warum `Shift + Z`?* Damit schließt du die `Z`-Achse aus – das Loch wird ausschließlich in `X` und `Y` skaliert, ohne die `0.1 cm` Materialdicke der Strebe zu verändern (`[01:42:42]`).
3. `[01:43:40]` **Exakt auf `0.5 cm` Durchmesser mit Hilfswürfel & Active-Snapping:**
   - **Hilfswürfel anlegen:** In den **Object Mode (`Tab`)** wechseln → **`Shift + A` → Mesh → Cube** → unten links im **Add Cube**-Panel **Size: `0.5 cm`** einstellen (Objekt `Cube.001`; für ein Außenloch per `G → Y` bzw. `N → Item` auf dessen Mittelpunkt schieben, für das Mittelloch bei `X = 0, Y = 0` belassen).
   - **Snapping einstellen:** Oben mittig im **3D-Viewport-Header** das **Snap**-Magnet-Icon einschalten (`Shift + Tab`) und im **Snap-Dropdown** daneben einstellen: **Snap Base: `Active`**, **Snap Target: `Edge`** (bzw. *Vertex/Edge* für die Würfelkante) sowie unter **Affect** **`Scale`** aktivieren (`[01:44:55]`–`[01:46:47]`).
   - **Exakte Auswahl & Klickfolge:** Zurück auf die Strebe (`Cube`) → **Edit Mode (`Tab`)** → **Vertex Select (`1`)** → alle Rand-Vertices (oben & unten) des Lochs markieren, wobei ein auf der Kantenrichtung liegender **Rand-Vertex des Lochs als ALLERLETZTES** per `Shift + Linksklick` gewählt wird (er leuchtet **weiß** als *Active Vertex*) → **`S` → `Shift + Z`** drücken → Maus auf die passende **Kante des `0.5 cm`-Hilfswürfels** ziehen bis der weiße Vertex einrastet → **`Linksklick`** (`[01:46:50]`). Danach oben im Header **Transform Pivot Point** zurück auf **Median Point** stellen (`[01:46:08]`), Snapping mit `Shift + Tab` deaktivieren und `Cube.001` löschen/ausblenden.
   - **Erwartetes Ergebnis:** Da der weiße aktive Loch-Vertex exakt auf der `±0.25 cm`-Kante des zentrierten `0.5 cm`-Hilfswürfels einrastet, erhält das Loch exakt `0.5 cm` Durchmesser bei unveränderter `0.1 cm` Materialdicke. *(Für das Boolean-Loch passt du stattdessen direkt den Cutter-Zylinder auf `Radius = 0.25 cm` an.)*

![Skalieren mit S + Shift+Z und Active-Vertex-Snapping](screenshots/18_skalieren_mit_s_shift_z_snap.jpg)

---

## 9. Realistische Kanten-Bevels & Ausblick auf Geometry Nodes (`[01:48:56]`)

Da beim komplexen Lochstreben-Setup ein zweiter globaler *Bevel*-Modifier wegen der engen Maße klemmt (`[01:50:18]`–`[01:51:32]`), demonstriert der Kurs das Prinzip an einem `2 cm`-Testwürfel (`[01:51:54]`):

1. `[01:52:05]` **Testwürfel & Bevel-Modifier anlegen:**
   - **Modus / UI-Ort:** Im **Object Mode (`Tab`)** **`Shift + A` → Mesh → Cube** wählen → im **Add Cube**-Panel unten links **Size: `2 cm`** eintragen (`Cube.001`) und per **`G → X`** neben die Strebe schieben.
   - **Klickfolge:** Bei markiertem `Cube.001` unter **Properties → Modifiers** (*Schraubenschlüssel-Symbol*) **Add Modifier → Generate → Bevel** hinzufügen und exakt konfigurieren: **Width Type: `Offset`**, **Amount: `0.1 cm`**, **Segments: `12`**, **Limit Method: `Angle`** mit **Angle: `30°`**, unter **Geometry** **Clamp Overlap** (und *Loop Slide*) aktiv lassen → anschließend im Viewport `Rechtsklick` auf `Cube.001` → **Shade Auto Smooth** (`[01:53:44]`).
   - **Erwartetes Ergebnis:** Alle `90°`-Kanten des Würfels werden gleichmäßig mit `0.1 cm` Radius und `12` Segmenten weich abgerundet, ohne sichtbare Facetten-Stufen.
2. `[01:53:51]` *Praxis-Tipp für realistische Renderings:* In der Realität gibt es fast keine rasiermesserscharfen 90°-Kanten – selbst kleine Fasen (`0.1 cm`) fangen Lichtreflexe ein und lassen Objekte sofort glaubwürdiger wirken (`[01:54:22]`–`[01:55:03]`).
3. `[01:49:06]` / `[01:55:26]` **Ausblick auf nächste Woche:** Da manuelle und modifier-basierte Bohrungen bei vielen Wiederholungen an Grenzen stoßen, startet im nächsten Teil das Thema **Geometry Nodes** (komplett prozedurales/parametrisches Modeling).

![Realistischer Kanten-Bevel am 2-cm-Würfel](screenshots/19_bevel_kanten_realismus_cube.jpg)

---

## 10. Shortcut- & Parameter-Cheat-Sheet

| Shortcut / Menü | Funktion |
| :--- | :--- |
| `Mean Crease` (`0.00` – `1.00`) | Steuert Kantenschärfe für **Subdivision Surface** (N-Panel → *Item → Edges Data*) |
| `Shift + N` (*Recalculate Outside*) | Richtet alle Flächen-Normalen sauber nach außen aus |
| *Viewport Shading → Backface Culling* | Blendet Rückseiten von Flächen aus (macht umgedrehte Normals sofort sichtbar) |
| `Shift + Numpad 7` (*Align View to Active*) | Richtet die Ansicht senkrecht zur ausgewählten Fläche aus |
| `,` (Komma) | Pie-Menu für **Transform Orientation** (*Global*, *Normal*, *View*, *Local*) |
| `X` → *Limited Dissolve* | Entfernt überflüssige Schnittkanten auf ebenen Flächen zu sauberen NGons |
| `S` → `Shift + Z` | Skaliert nur in der **XY-Ebene** (Materialdicke `Z` bleibt unverändert) |
| **Transform Pivot Point** | Zentrum für Rotation/Skalierung (*Median Point*, *Active Element*, *3D Cursor*) |

### Verwendete Modifier-Einstellungen (Überblick)

| Modifier | Wichtige Einstellungen |
| :--- | :--- |
| **Bevel** | `Offset`, `Amount = 0.5 cm`, `Limit Method = Weight` (`0.70` für `0.35 cm`-Loch), `Clamp Overlap` aktiv |
| **Boolean** | `Difference`, `Object = Cylinder` (`Depth = 0.2 cm` Überstand), `Solver = Exact` (`Self Intersection` + `Hole Tolerant`), **vor** dem *Mirror* platzieren |
| **Mirror** | `Axis = X, Y`, `Merge = 0.01 cm` |
| **Subdivision Surface** | `Catmull-Clark`, `Levels Viewport = 1–3`, `Render = 2`, *Use Creases* aktiv |
| **Smooth by Angle** | `Angle = 30°` |

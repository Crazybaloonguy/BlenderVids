# Blender 5.2 – Übung 01: Lochstrebe (Grundlagen, Origin, Mirror- & Bevel-Workflow)

- **Quelle:** `D:\BlenderVids\2026-10-06 17-35-28.mp4`
- **Videodauer:** `01:25:44` (85 Minuten)
- **Erkannte Software-Version:** **Blender 5.2.0 LTS** (Render Engine: Cycles, Einheiten: Zentimeter)
- **Ziel des Teils:** Bau der ersten Komponente eines Metallbaukasten-Krans (eine abgerundete 5-Loch-Metallstrebe) und Aufbau eines sauberen, **parametrischen/nicht-destruktiven Workflows** mit *Apply Scale*, *Origin/3D-Cursor*, *Mirror Modifier* und *Bevel Modifier (via Edge Weight)*.
- **Projektdatei aus dem Video:** `uebung-001.blend`

> [!NOTE]
> **Einordnung im Kurs:** Die ersten 50 Sekunden (`[00:00:00]`–`[00:00:49]`) betreffen Organisatorisches zur Teams-Aufnahme. Ab `[00:00:49]` startet die eigentliche Blender-Übung. Ab `[01:19:47]` bis Videoende folgen organisatorische Hinweise zu Abgaben, Presets (`Preferences` & `Startup File`, Hinweis auf Flatpak-Pfade) und Anwesenheit.

---

## Inhaltsverzeichnis

1. [Arbeitsbereich & Grundeinstellungen (`[00:00:00]`)](#1-arbeitsbereich--grundeinstellungen-000000)
2. [Grundkörper anlegen & Maße setzen (`[00:01:04]`)](#2-grundkörper-anlegen--maße-setzen-000104)
3. [Warum „Apply Scale“ so wichtig ist (`[00:04:35]`)](#3-warum-apply-scale-so-wichtig-ist-000435)
4. [Origin & 3D-Cursor: Objekt exakt auf `Z = 0` legen (`[00:10:52]`)](#4-origin--3d-cursor-objekt-exakt-auf-z--0-legen-001052)
5. [Viewport Clipping anpassen (`[00:17:06]`)](#5-viewport-clipping-anpassen-001706)
6. [Speichern & automatische Versionierung (`[00:26:56]`)](#6-speichern--automatische-versionierung-002656)
7. [Referenz & erster Ansatz: Manueller Bevel (`[00:29:10]`)](#7-referenz--erster-ansatz-manueller-bevel-002910)
8. [Shading-Glättung & doppelte Vertices bereinigen (`[00:34:00]`)](#8-shading-glättung--doppelte-vertices-bereinigen-003400)
9. [Parametrischer Workflow: Mesh teilen & Mirror-Modifier (`[00:44:25]`)](#9-parametrischer-workflow-mesh-teilen--mirror-modifier-004425)
10. [Mirror-Falle „Merge Distance“ lösen (`[00:57:40]`)](#10-mirror-falle-merge-distance-lösen-005740)
11. [Viertel-Symmetrie mit Knife-Tool (`K`) & 2-Achsen-Mirror (`[01:09:47]`)](#11-viertel-symmetrie-mit-knife-tool-k--2-achsen-mirror-010947)
12. [Parametrischer Bevel-Modifier mit Edge Weight (`[01:14:00]`)](#12-parametrischer-bevel-modifier-mit-edge-weight-011400)
13. [Shortcut- & Parameter-Cheat-Sheet](#13-shortcut---parameter-cheat-sheet)

---

## 1. Arbeitsbereich & Grundeinstellungen (`[00:00:00]`)

Zu Beginn ist die Szene in **Blender 5.2.0 LTS** auf Zentimeter-Einheiten eingerichtet. Unten links läuft ein Screencast-Overlay mit, das alle Maus- und Tastatureingaben anzeigt.

![Blender-Arbeitsbereich zu Beginn](screenshots/01_workspace_uebersicht.jpg)

---

## 2. Grundkörper anlegen & Maße setzen (`[00:01:04]`)

1. `[00:01:15]` Im **3D Viewport** (Workspace *Layout*, Modus oben links: **Object Mode**) mit `Shift + A` das *Add*-Menü öffnen und **Mesh → Cube** klicken (oder im Header-Menü **Add → Mesh → Cube**).
   - *Erwartetes Ergebnis:* Ein neuer Würfel (`Cube`) erscheint im Weltursprung (`0, 0, 0`, Position des rot-weißen **3D-Cursors**) und taucht rechts oben im *Outliner* unter `Scene Collection → Collection` auf.
2. `[00:02:04]` **Sofort danach** (bevor du in den Viewport klickst oder ein anderes Werkzeug wählst) unten links das zugeklappte Operator-Panel **Add Cube** (*Adjust Last Operation*) per `Linksklick` auf `> Add Cube` öffnen und prüfen:
   - **Size:** `2 cm`
   - **Align:** `3D Cursor`
   - **Location X / Y / Z:** `0 cm`
   - *Wichtig:* Sobald du irgendwohin klickst oder eine neue Aktion startest, verschwindet dieses Panel endgültig.

![Neuer Würfel mit Add-Cube-Panel](screenshots/02_add_cube_2cm.jpg)

3. `[00:02:44]` Mit dem Mauszeiger im 3D Viewport `N` drücken, um rechts das **N-Panel** (*Sidebar*) auszuklappen, und dort auf den vertikalen Tab **Item** klicken → Abschnitt **Transform**.
4. `[00:03:30]` Bei ausgewähltem `Cube` (orange Umrandung) unter **Dimensions** die Grundmaße der Metallstrebe der Reihe nach eintragen (jeweils ins Feld `Linksklick` → Zahl tippen → `Enter`):
   - **X (Breite):** `1` (`1 cm`)
   - **Y (Länge):** `5` (`5 cm`)
   - **Z (Dicke):** zunächst `0.2` (`0.2 cm`), ab `[00:06:12]` auf **`0.1` (`0.1 cm` = `1 mm`)** verfeinert.
   - *Erwartetes Ergebnis:* Der Würfel verformt sich zu einem flachen Quader (`1 cm × 5 cm × 0.2 cm` bzw. `0.1 cm`). Gleichzeitig springt darüber **Scale** auf ungleichmäßige Faktoren (`X = 0.500`, `Y = 2.500`, `Z = 0.100`), und unten in der Statusleiste erscheint die Warnung *„Active object has non-uniform scale“*.

![N-Panel Item mit angepassten Dimensions und unapplied Scale](screenshots/03_n_panel_dimensions_scale.jpg)

> [!TIP]
> **Warum?** *Dimensions* sind die sichtbaren Außenmaße in cm, während **Scale** der Multiplikator gegenüber dem ursprünglichen 2-cm-Würfel ist (`Scale = 0.5` → `1 cm`). Sobald du nur *Dimensions* veränderst, passt Blender im Hintergrund automatisch *Scale* an.

---

## 3. Warum „Apply Scale“ so wichtig ist (`[00:04:35]`)

Blender unterscheidet zwischen der sichtbaren Größe (*Dimensions*) und dem internen Basis-Mesh, das mit dem *Scale*-Faktor multipliziert wird. Beim Rendern fällt das nicht auf (`[00:06:31]`), aber viele Modellier-Werkzeuge (z. B. *Bevel*) und Modifier rechnen im lokalen, unskalierten Raum des Basis-Meshes!

### Vorher-Nachher-Test mit Bevel (`[00:07:54]`)

1. `[00:07:54]` Mit `Cube` ausgewählt `Tab` drücken → **Edit Mode** (oben links im Viewport-Header), dann `2` drücken (oder das mittlere Icon oben links anklicken) → **Edge Select**.
2. `[00:07:57]` Eine der beiden kurzen oberen Außenkanten (z. B. vorne entlang der X-Achse) per `Linksklick` markieren, `Strg + B` (*Bevel*) drücken, die Maus leicht bewegen, mit `Linksklick` bestätigen und im *Bevel*-Panel unten links `Segments` auf `5` setzen (oder während des Ziehens am Mausrad drehen).
   - **Erwartetes Ergebnis ohne Apply Scale:** Die Rundung/Abfasung wirkt entlang der stark gestauchten bzw. gestreckten Achsen völlig verzerrt (`[00:08:35]`), weil Blender intern noch mit dem ungleichmäßig skalierten 2-cm-Basiswürfel rechnet. (Den Test-Bevel anschließend mit `Strg + Z` rückgängig machen.)

![Bevel vor Apply Scale](screenshots/04_bevel_ohne_apply_scale.jpg)

3. `[00:09:53]` Mit `Tab` zurück in den **Object Mode** wechseln (`Cube` bleibt orange markiert), dann im Viewport-Header klicken: **Object → Apply → Scale** (oder Shortcut `Strg + A` → **Scale**).
4. `[00:10:02]` Im **N-Panel → Item → Transform** prüfen: Alle drei **Scale**-Werte stehen jetzt wieder auf **`1.000`** (`X/Y/Z = 1.000`), während *Dimensions* bei `1 cm × 5 cm × 0.1 cm` bleibt; die Statusleisten-Warnung verschwindet.
   - **Erwartetes Ergebnis nach Apply Scale:** Ein erneuter Test mit `Tab` (Edit Mode) → Kante `Linksklick` → `Strg + B` (`[00:10:15]`) fasst die Kante gleichmäßig und unverzerrt ab. (Test-Bevel danach wieder mit `Strg + Z` rückgängig machen.)

![Bevel nach Apply Scale](screenshots/05_bevel_nach_apply_scale.jpg)

> [!IMPORTANT]
> **Faustregel für Blender:** Nach jeder Größenänderung eines Objekts im *Object Mode* sofort **Object → Apply → Scale** (`Strg + A` → *Scale*) ausführen, bevor du im *Edit Mode* Werkzeugoperationen wie *Bevel* oder *Inset* nutzt.

---

## 4. Origin & 3D-Cursor: Objekt exakt auf `Z = 0` legen (`[00:10:52]`)

Standardmäßig liegt der **Origin** (oranger Punkt = Drehpunkt, Skalierungszentrum und Referenz für *Location*) genau in der Mitte des Quaders. Bei `Location Z = 0 cm` steckt die untere Hälfte des Objekts daher unterhalb der Bodenebene (`Z = 0`, im Video testweise mit einer Hilfs-`Plane` auf `Z = 0` sichtbar gemacht).

![Origin und 3D-Cursor im Zentrum](screenshots/06_origin_und_3d_cursor.jpg)

So verschiebst du den Origin exakt auf die Unterseite der Strebe:

1. `[00:12:40]` Mit `Cube` ausgewählt `Tab` drücken → **Edit Mode**, dann `3` drücken (oder das rechte Flächen-Icon im Viewport-Header anklicken) → **Face Select**.
2. `[00:14:18]` Die Ansicht mit gedrückter `Mittlerer Maustaste` leicht von unten kippen und per `Linksklick` ausschließlich die **unterste große Fläche** des Quaders markieren (Statusleiste: `Faces: 1/6`). Im **N-Panel → Item → Transform → Median** (`Local`) liegt ihr Mittelpunkt bei `Z = -0.05 cm` (bei `0.1 cm` Gesamtdicke).
3. `[00:14:59]` Mit dem Mauszeiger im 3D Viewport `Shift + S` drücken (Snap Pie-Menu) und **Cursor to Selected** wählen (oder Taste `2` drücken).
   - *Erwartetes Ergebnis:* Der rot-weiße **3D-Cursor** dient als exakter Zwischenspeicher und springt von `(0, 0, 0)` auf den Flächenmittelpunkt unten (`0, 0, -0.05 cm`).

![Cursor to Selected auf unterer Fläche](screenshots/07_cursor_to_selected.jpg)

4. `[00:20:39]` Mit `Tab` zurück in den **Object Mode** wechseln (Origin-Änderungen betreffen das ganze Objekt und sind nur im Object Mode verfügbar).
5. `[00:20:42]` Bei ausgewähltem `Cube` im Viewport-Header-Menü klicken: **Object → Set Origin → Origin to 3D Cursor**.
   - *Erwartetes Ergebnis:* Nur der orange **Origin-Punkt** wandert auf die Unterseite (`Z = -0.05 cm`) zum 3D-Cursor; der Quader selbst bewegt sich noch nicht.
6. `[00:21:10]` Im **N-Panel → Item → Transform → Location** steht `Z` nun auf `-0.05 cm`. In das `Z`-Feld klicken, **`0`** eintippen und `Enter` drücken.
   - *Erwartetes Ergebnis:* Die komplette Strebe rückt um `0.05 cm` nach oben und liegt nun mit ihrer Unterseite exakt plan auf der Bodenebene `Z = 0`.

![Origin auf 3D-Cursor gesetzt und Z auf 0 gestellt](screenshots/09_set_origin_to_3d_cursor.jpg)

> [!TIP]
> **Warum so umständlich statt einfach `Location Z = +0.05 cm`?**  
> Wenn der Origin auf der Unterseite liegt, weißt du ab sofort immer: **`Location Z = 0` bedeutet „liegt exakt plan auf dem Boden“** – egal wie dick das Objekt ist oder wie oft du es verschiebst (`[00:21:38]`). (Alternativ kann man die Geometrie auch im *Edit Mode* um die halbe Höhe nach oben schieben und *Apply Location* nutzen, `[00:22:48]`.)

---

## 5. Viewport Clipping anpassen (`[00:17:06]`)

Da Blender standardmäßig auf Meter-Szenen (2-Meter-Standardwürfel) ausgelegt ist, liegt der Standard-Wert für **Clip Start** bei `1 cm`. Bei sehr kleinen Objekten im Millimeter-/Zentimeterbereich (wie einer 1 mm dünnen Strebe) schneidet die Viewport-Kamera beim nahen Heranzoomen das Modell auf (`[00:18:55]`).

1. `[00:16:46]` Im 3D Viewport rechts im **N-Panel** (`N`) auf den vertikalen Tab **View** klicken → Abschnitt **View** (ganz oben).
2. `[00:20:00]` Ins Feld **Clip Start** klicken (Standard: `1 cm`), **`0.1`** (`0.1 cm`) eintippen und mit `Enter` bestätigen.
   - *Erwartetes Ergebnis:* Nahes Heranzoomen an Kanten im Millimeterbereich schneidet das Mesh nicht mehr auf.  
   *(Hinweis: Im selben Tab direkt darunter unter **3D Cursor → Location** siehst du jederzeit die Koordinaten des 3D-Cursors – aktuell `0, 0, -0.05 cm` – und kannst sie dort bei Bedarf wieder auf `0, 0, 0` zurücksetzen.)*

![N-Panel View mit Clip Start](screenshots/08_viewport_clip_start.jpg)

---

## 6. Speichern & automatische Versionierung (`[00:26:56]`)

1. `[00:27:18]` `Strg + S` drücken (oder **File → Save**), im Dialog *Blender File View* in den gewünschten Projektordner navigieren, unten ins Dateinamensfeld **`uebung-001.blend`** eintragen und auf **Save Blender File** klicken (oder `Enter`).
2. `[00:27:37]` *Erwartetes Ergebnis:* In der Titelleiste erscheint der Dateiname `uebung-001`. Ab dem ersten Speichern aktiviert Blender die automatische Versionierung & Autosave: Beim nächsten `Strg + S` wird der vorherige Stand als `.blend1` gesichert und der neue Stand in `.blend` geschrieben.

![Speicherdialog uebung-001.blend](screenshots/10_speichern_blend_datei.jpg)

---

## 7. Referenz & erster Ansatz: Manueller Bevel (`[00:29:10]`)

Als Vorlage dient ein Metallbaukasten-Modell (Lochstreben mit abgerundeten Enden und 5 Bohrungen, `[00:30:06]`–`[00:31:10]`). Die Bohrungen folgen in späteren Teilen; hier geht es zuerst um die saubere abgerundete Grundform.

![Referenzbild Metallbaukasten](screenshots/11_referenzbild_lochstrebe.jpg)

### Direkter/manueller Weg (`[00:32:05]`)

1. `[00:32:09]` Mit `Cube` ausgewählt `Tab` drücken → **Edit Mode**, dann `2` drücken → **Edge Select**.
2. `[00:32:14]` Zu einem der beiden kurzen Enden (z. B. `-Y`-Ende) zoomen, eine der **beiden kurzen vertikalen Eckenkanten** per `Linksklick` markieren, `Shift` gedrückt halten und die **gegenüberliegende vertikale Eckenkante** desselben Endes mit `Shift + Linksklick` dazunehmen (Statusleiste: `Edges: 2/12`).
3. `[00:32:22]` `Strg + B` drücken, sofort `Linksklick` zum Bestätigen ausführen (ohne wegzuklicken) und im Operator-Panel **Bevel** unten links eintragen:
   - **Affect:** `Edges`
   - **Width Type:** `Offset`
   - **Width:** `0.5 cm` (halbe Objektbreite von `1 cm`, damit sich beide Rundungen exakt in der Mitte treffen)
   - **Segments:** `16` (Anzahl der Unterteilungen – je höher, desto glatter die Rundung)
   - (**Profile Shape:** `0.500`, **Loop Slide:** aktiviert)
   Anschließend einmal in den leeren Viewport klicken, um das Werkzeug abzuschließen.
   - *Erwartetes Ergebnis:* Das gewählte Strebenende wird zu einem Halbkreis mit `0.5 cm` Radius abgerundet (`16` sichtbare flache Segmente pro Viertelbogen).

![Manueller Bevel mit 0.5 cm und 16 Segmenten](screenshots/12_bevel_rundung_16_segmente.jpg)

---

## 8. Shading-Glättung & doppelte Vertices bereinigen (`[00:34:00]`)

Nach dem Bevel sind an der Rundung noch einzelne Facetten sichtbar (`[00:34:00]`).

### Auto Smooth & Smooth by Angle (`[00:34:42]`)

1. `[00:34:45]` Mit `Tab` in den **Object Mode** wechseln, `Rechtsklick` direkt auf das ausgewählte Objekt im 3D Viewport → **Shade Auto Smooth** klicken.
   - *Erwartetes Ergebnis:* Blender 5.2 fügt automatisch im *Properties-Editor → Modifiers* (Schraubenschlüssel-Tab) den Modifier **Smooth by Angle** hinzu (`[00:36:40]`). Die Seitenflächen des Halbkreises wirken glatt, allerdings bleibt vorne in der Scheitelmitte eine harte vertikale Naht sichtbar.
   - Im Vergleich zu *Shade Smooth* (glättet gnadenlos alle Kanten) glättet *Smooth by Angle* nur Flächenübergänge unterhalb des eingestellten Winkels (Standard: **`30°`**, `[00:37:37]`). Bei sehr flachen Übergängen kann man den Winkel gezielt feinjustieren (Test im Video: `5.7°` bzw. `~5.4°`, `[00:37:22]`).

![Shade Auto Smooth mit Nahtfehler in der Mitte](screenshots/13_shade_auto_smooth_mit_fehler.jpg)

![Smooth by Angle Modifier](screenshots/14_smooth_by_angle_modifier.jpg)

### Warum entsteht in der Mitte der Rundung eine sichtbare Naht? (`[00:37:47]`)

Weil die beiden Seitenkanten jeweils `0.5 cm` weit aufeinander zu gebevelt wurden (`0.5 cm + 0.5 cm = 1.0 cm` Gesamtbreite), treffen sich in der Scheitelmitte der Rundung je zwei Vertices exakt auf derselben Position (`2 × 2` übereinanderliegende Vertices, `[00:38:35]`–`[00:39:09]`). Das Shading interpretiert diese unverbundenen Kanten als harten Bruch.

**Lösung mit Merge by Distance (`[00:40:06]`):**

1. `[00:40:08]` Mit `Tab` zurück in den **Edit Mode** wechseln und `A` drücken, um **alle Vertices** auszuwählen (Statusleiste: `Verts: 72/72`, alles leuchtet orange).
2. `[00:40:32]` Über die Werkzeugsuche (`Leertaste` bzw. `F3`) `Merge by Distance` eintippen und mit `Enter` ausführen (alternativ `M` → **By Distance** klicken).
3. `[00:41:31]` *Erwartetes Ergebnis:* Unten in der Statusleiste erscheint **`Removed 2 vertices`** (`Verts: 70/70`), und die harte vertikale Shading-Naht vorne in der Mitte verschwindet sofort.
4. `[00:42:12]` Direkt nach dem Ausführen lässt sich unten links im Operator-Panel **Merge by Distance** (per `Linksklick` aufklappen) der **Merge Distance**-Schwellwert prüfen/anpassen (Standard z. B. `0.0001 m` bzw. `0.01 cm`–`0.1 cm` je nach Szene – bei kleinen Modellen immer klein halten, damit keine benachbarten Bevel-Segmente verschmelzen).

![Merge by Distance entfernt 2 Vertices](screenshots/15_merge_by_distance.jpg)

---

## 9. Parametrischer Workflow: Mesh teilen & Mirror-Modifier (`[00:44:25]`)

Das manuelle Beveln hat zwei Nachteile (`[00:44:20]`): Es wurde nur an einem Ende durchgeführt und ist danach fest in der Geometrie gebacken (nicht mehr parametrisch änderbar). Deshalb baut der Kurs ab hier auf einen **Modifier-basierten (nicht-destruktiven) Workflow** um (`[00:46:35]`).

### Warum ein ungeteiltes Mesh beim Mirror-Modifier nicht funktioniert (`[00:47:32]`)

1. `[00:47:16]` Im **Object Mode** (`Tab`) rechts im **Properties-Editor** auf den blauen Schraubenschlüssel-Tab (**Modifiers**) klicken → **Add Modifier → Generate → Mirror** wählen.
2. `[00:48:20]` Wenn du jetzt unter **Axis** einfach **Y** aktivierst (und **X** deaktivierst), spiegelt Blender die *gesamte* ungeteilte Strebe in sich selbst – die abgerundete Seite wird auf das eckige Ende gespiegelt und umgekehrt.
   - *Erwartetes Ergebnis:* Optisch entsteht wieder eine rechteckige Box mit überlappender Geometrie (`[00:48:25]`). Danach `Axis: Y` wieder ausschalten.

![Mirror Modifier auf ungeteiltem Objekt](screenshots/16_mirror_modifier_erste_achse.jpg)

### Mesh sauber entlang der X-Achse halbieren (`[00:49:43]`)

1. `[00:49:10]` In der Kopfzeile des **Mirror**-Modifiers das **Edit-Mode-Icon** (Dreieck/Quadrat-Symbol links neben dem Monitor-Icon) vorübergehend deaktivieren, damit die gespiegelte Hälfte beim Schneiden im Edit Mode nicht stört.
2. `[00:50:17]` Mit `Tab` in den **Edit Mode** wechseln, `Strg + R` (*Loop Cut*) drücken, mit der Maus über die **gerade kurze Rückkante** (`+Y`-Ende) fahren, bis eine mittige gelbe/magenta Schnittlinie erscheint → `Linksklick` zum Setzen → sofort `Rechtsklick` (oder `Enter`), damit der Schnitt exakt mittig auf `X = 0` einrastet (`[00:50:39]`).  
   *(Hinweis: Da die vordere Seite abgerundet ist und oben/unten jeweils ein N-Gon liegt, schneidet der Loop Cut nur die Rück- und Seitenkante, nicht aber automatisch über die große Deck-/Bodenfläche nach vorne durch, `[00:50:47]`.)*
3. `[00:52:01]` Mit `1` in den **Vertex Select**-Modus schalten. Auf der **Oberseite** per `Linksklick` den neuen mittleren Vertex auf der geraden Rückkante markieren, dann mit `Shift + Linksklick` den mittleren Vertex vorne am Scheitelpunkt der Rundung dazunehmen (`Verts: 2/72`, der zuletzt gewählte Vertex leuchtet weiß) und **`J`** (*Connect Vertex Path*) drücken (`[00:52:45]`).
   - *Wichtig:* Unbedingt **`J`** verwenden und **nicht `F`** – `J` schneidet das bestehende N-Gon tatsächlich in zwei Hälften durch, während `F` nur eine lose Kante darüberlegt und die Fläche ungeteilt lässt.
4. `[00:53:09]` Unter die Strebe drehen (`Mittlere Maustaste` ziehen) und exakt dasselbe auf der **Unterseite** wiederholen (hinteren Mittel-Vertex `Linksklick` + vorderen Mittel-Vertex `Shift + Linksklick` → **`J`**).
   - *Erwartetes Ergebnis:* Oben und unten läuft nun eine durchgehende Mittelkante exakt auf `X = 0`.

![Loop Cut und Connect Vertex Path mit J](screenshots/17_loop_cut_und_connect_j.jpg)

5. `[00:53:48]` In die **Draufsicht** wechseln (`Numpad 7` oder `Alt + Mittlere Maustaste` gedrückt halten und nach unten ziehen) und **X-Ray** aktivieren (`Alt + Z` oder Überlappungs-Icon oben rechts im Viewport-Header, `[00:55:05]`). Mit der Auswahlbox (`Linksklick` + ziehen) **ausschließlich die Vertices einer Längshälfte** (z. B. `X > 0` oder `X < 0`) einrahmen – **die Mittelachse (`X = 0`) dabei unbedingt aussparen**! Danach **`X`** drücken → **Vertices** klicken (`[00:57:10]`).
   - *Warum X-Ray (`Alt + Z`)?* Ohne X-Ray erfasst die Auswahlbox nur die sichtbaren Vertices auf der Oberseite und lässt die Punkte auf der Unterseite stehen. (Falls versehentlich ein Punkt der Mittelachse mitgelöscht wurde: `Strg + Z` und die Box etwas weiter außen ansetzen.)
6. `[00:57:27]` Im **Mirror**-Modifier (rechts im *Modifiers*-Tab) das **Edit-Mode-Icon** wieder einschalten und unter **Axis** die Taste **`X`** aktivieren (`Y` bleibt noch aus).
   - *Erwartetes Ergebnis:* Es existiert im Edit Mode nur noch eine Längshälfte, die vom Mirror-Modifier entlang `X = 0` gespiegelt wird.

---

## 10. Mirror-Falle „Merge Distance“ lösen (`[00:57:40]`)

Trotz korrekter Halbierung erscheint vorne in der Mitte wieder eine unsaubere Naht bzw. es entstehen seltsam verzerrte Flächen (`[00:57:43]`).

![Mirror X auf halbierter Geometrie mit Fehler](screenshots/18_mirror_x_halbierte_geometrie.jpg)

### Ursache & Diagnose (`[01:05:30]`–`[01:07:31]`)

- Die Strebe ist insgesamt nur **`0.1 cm` (`1 mm`)** dick, und die schmalen Bevel-Segmente an der Rundung liegen noch enger beieinander (`< 0.1 cm`).
- Im **Mirror**-Modifier ist **Merge** aktiviert und steht standardmäßig auf **`0.1 cm`** (`Merge Distance` bestimmt, bis zu welchem Abstand Punkte an der Spiegelebene automatisch verschmolzen werden, `[01:06:45]`).
- Dadurch verschmilzt der Mirror-Modifier nicht nur die Mittelachse (`X = 0`), sondern zieht benachbarte Bevel-Vertices fälschlich in die Mitte!

### Lösung (`[01:07:35]`)

1. Im **Properties-Editor → Modifiers → Mirror** in das Zahlenfeld rechts neben **Merge** klicken (derzeit `0.1 cm`), **`0.01`** (`0.01 cm`) eintippen und `Enter` drücken.
2. *Erwartetes Ergebnis:* Sofort trennen sich die fälschlich verschmolzenen Bevel-Punkte wieder, die Geometrie-Artefakte verschwinden und die Rundung zeigt ein sauberes Shading (`Verts: 72`).

![Mirror Merge Distance auf 0.01 cm gestellt](screenshots/19_mirror_merge_distance_001.jpg)

---

## 11. Viertel-Symmetrie mit Knife-Tool (`K`) & 2-Achsen-Mirror (`[01:09:47]`)

Um nicht beide Enden separat bearbeiten zu müssen, wird das Mesh nun auch entlang der **Y-Achse** halbiert – am Ende modellierst du nur noch **ein Viertel** der Strebe, und der Mirror-Modifier spiegelt in **X und Y**.

1. `[01:10:13]` Im **Properties-Editor → Modifiers → Mirror** zusätzlich **Axis: Y** aktivieren (beide Buttons `X` und `Y` leuchten blau – zunächst noch ohne Y-Schnitt als Vorschau, weshalb beide Enden kurz eckig erscheinen).
2. `[01:10:40]` Im **Edit Mode** (`Tab`) in die **Draufsicht** wechseln (`Numpad 7` oder `Alt + Mittlere Maustaste` ziehen) und **X-Ray** (`Alt + Z`) aktiviert lassen. Da *Loop Cut* auf dem bereits geteilten N-Gon nicht greift, das **Knife-Tool** mit **`K`** starten (`[01:10:55]`).
3. `[01:11:22]` Im Knife-Tool den Startpunkt knapp außerhalb der Längsseite (etwa in der Mitte entlang Y) per `Linksklick` setzen und nacheinander folgende Hilfstasten drücken (Status prüfen unten links in der Statusleiste):
   - **`A`** drücken: **Angle Constraint** (Winkelrastung für einen exakt geraden, waagerechten Schnitt parallel zur X-Achse).
   - **`C`** drücken: **Cut Through** (schneidet komplett durch Oberseite, Unterseite und Seitenfläche durch, nicht nur durch die sichtbare Oberseite).
4. `[01:12:14]` Den Mauszeiger waagerecht quer über die gesamte Strebenbreite bis knapp hinter die gegenüberliegende Längskante führen, per `Linksklick` den Endpunkt setzen und mit **`Enter`** (oder `Leertaste`) den Schnitt bestätigen.

![Vierteln des Meshes mit dem Knife-Tool](screenshots/20_knife_tool_k_a_c.jpg)

5. `[01:12:32]` Mit `1` (**Vertex Select**) und aktivem **X-Ray** (`Alt + Z`) per Auswahlbox (`Linksklick` + ziehen) **ausschließlich die 4 neu geschnittenen Vertices** auf der waagerechten Schnittlinie einrahmen (`Verts: 4/42`). Im **N-Panel → Item → Transform → Median** ins Feld **Y** klicken, **`0`** eintippen und `Enter` drücken (`[01:12:42]`), damit die Schnittlinie exakt auf der Spiegelebene `Y = 0` liegt.
6. `[01:12:53]` Weiterhin in der Draufsicht mit aktivem **X-Ray** (`Alt + Z`) per Auswahlbox alle Vertices der **abgerundeten Hälfte** (`Y < 0` bzw. die bereits rund modellierte Seite – **ohne** die `Y = 0`-Schnittlinie!) markieren und mit **`X`** → **Vertices** löschen (`[01:13:16]`).
   - *Erwartetes Ergebnis:* Es bleibt absichtlich nur **ein eckiges Viertel** (`Verts: 8`, `Edges: 11`, `Faces: 4`) übrig, das durch den Mirror-Modifier (`X + Y`) wieder als vollständiger `1 cm × 5 cm × 0.1 cm`-Quader dargestellt wird (`[01:13:47]`). Die Rundung wird im nächsten Schritt komplett parametrisch per Modifier erzeugt.

---

## 12. Parametrischer Bevel-Modifier mit Edge Weight (`[01:14:00]`)

Jetzt erhält das Viertel-Grundobjekt einen nicht-destruktiven **Bevel-Modifier**, sodass Radius und Segmentzahl jederzeit nachträglich änderbar bleiben.

### Reihenfolge im Modifier-Stack (`[01:14:12]`)

Der Modifier-Stack im **Properties-Editor → Modifiers** arbeitet streng **von oben nach unten**. Über **Add Modifier → Generate → Bevel** den neuen Modifier hinzufügen und über das **8-Punkte-Griffsymbol** rechts in seiner Kopfzeile ganz nach oben ziehen, sodass die finale Reihenfolge lautet:

1. **Bevel** (ganz oben – rundet die definierte Außenkante am Viertel)
2. **Mirror** (`Axis: X` + `Y`, `Merge: 0.01 cm` – spiegelt das abgerundete Viertel zur kompletten Strebe)
3. **Smooth by Angle** (`Angle: 30°` – sorgt für weiches Shading an den Rundungen)

![Bevel-Modifier über dem Mirror-Modifier mit Limit Method Angle](screenshots/21_bevel_modifier_limit_method.jpg)

### Bevel gezielt über „Weight“ steuern (`[01:15:20]`)

Mit der Standard-Einstellung `Limit Method: Angle (30°)` würde der Bevel-Modifier *alle* 90°-Kanten (auch oben und unten) abfasen (`[01:15:39]`). Stattdessen soll **nur die eine vertikale Außenkante** abgerundet werden:

1. `[01:16:06]` Im **Bevel**-Modifier (oberster Eintrag im *Modifiers*-Tab) einstellen:
   - **Affect:** `Edges`
   - **Width Type:** `Offset`
   - **Amount:** `0.5 cm`
   - **Segments:** `16`
   - **Limit Method:** im Dropdown auf **`Weight`** umstellen (Edge Weight Attribute: `bevel_weight_edge`)
   - *Erwartetes Zwischenergebnis:* Zunächst verschwindet jede Abfasung, weil alle Kanten standardmäßig ein *Bevel Weight* von `0.00` haben (`[01:16:22]`).
2. `[01:16:19]` Mit `Tab` in den **Edit Mode** wechseln, `2` drücken (**Edge Select**) und die **eine vertikale Außenkante** an der äußersten Ecke des Viertels (zwischen Ober- und Unterseite am äußeren X/Y-Eckpunkt) per `Linksklick` auswählen (Statusleiste: `Edges: 1/11`).
3. `[01:16:38]` Im **N-Panel → Item → Edge Data → Bevel Weight** ins Zahlenfeld klicken, **`1.00`** eintippen und mit `Enter` bestätigen (`[01:17:12]`).
   - *Funktionsweise & Ergebnis:* Das `bevel_weight_edge` wirkt wie ein Multiplikator auf den *Amount*-Wert des Modifiers (`0.00` = keine Rundung, `1.00` = volle `0.5 cm`, `0.50` = `0.25 cm` Radius, `[01:17:52]`). Die eine gewichtete Eckkante wird mit 16 Segmenten rundgeformt und über **Mirror (X + Y)** automatisch auf alle vier Ecken der Strebe übertragen.

![Endergebnis: Viertel-Modell mit Mirror X+Y und Bevel-Modifier via Weight](screenshots/22_bevel_weight_ergebnis.jpg)

Damit steht die vollständig parametrische, auf dem Boden (`Z = 0`) liegende Grundform der Lochstrebe – Breite, Dicke, Segmentanzahl und Eckenradius lassen sich ab jetzt jederzeit verlustfrei anpassen (`[01:19:07]`).

---

## 13. Shortcut- & Parameter-Cheat-Sheet

### Wichtige Shortcuts aus Teil 1

| Shortcut / Aktion | Funktion |
| :--- | :--- |
| `Shift + A` | Objekt / Mesh hinzufügen (*Add*-Menü) |
| `N` | Rechte Seitenleiste (*Sidebar*: Item / Tool / View) ein-/ausblenden |
| `Tab` | Zwischen **Object Mode** und **Edit Mode** wechseln |
| `1` / `2` / `3` (im Edit Mode) | Auswahlmodus: **Vertex** / **Edge** / **Face** |
| `Strg + A` → *Scale* | Skalierung auf `1.000` zurücksetzen (*Apply Scale*) |
| `Shift + S` | Snap Pie-Menu (z. B. `2` = *Cursor to Selected*) |
| `Strg + B` | Kanten/Punkte direkt abfasen (*Bevel*) |
| `A` | Alles auswählen |
| `Leertaste` / `F3` | Werkzeugsuche (z. B. *Merge by Distance*) |
| `Strg + R` | *Loop Cut* setzen |
| `J` | Zwei ausgewählte Vertices über Fläche verbinden (*Connect Vertex Path*) |
| `Alt + Mittlere Maustaste` (ziehen) | Schnell zwischen Ortho-Ansichten (Top/Front/Side) wechseln |
| `Alt + Z` | **X-Ray**-Ansicht umschalten (durch Geometrie hindurch sehen/auswählen) |
| `X` → *Vertices* | Ausgewählte Vertices löschen |
| `K` (dann `A`, `C`, `Enter`) | **Knife-Tool** (`A` = Winkelrastung, `C` = Durchschneiden) |
| `Strg + S` | `.blend`-Datei speichern (legt automatisch `.blend1`-Backup an) |

### Verwendete Ziel-Parameter (Lochstrebe – Basis)

| Bereich | Einstellung / Wert |
| :--- | :--- |
| **Maße (Dimensions)** | `X = 1 cm`, `Y = 5 cm`, `Z = 0.1 cm` (`1 mm`) |
| **Scale (nach Apply)** | `1.000 / 1.000 / 1.000` |
| **Origin** | Unterseite zentriert (`Location Z = 0 cm`) |
| **Viewport Clip Start** | `0.1 cm` (N-Panel → *View*) |
| **Modifier 1: Bevel** | `Edges`, `Offset`, `Amount = 0.5 cm`, `Segments = 16`, `Limit Method = Weight` (`bevel_weight_edge = 1.00`) |
| **Modifier 2: Mirror** | `Axis = X, Y`, `Merge = 0.01 cm` |
| **Modifier 3: Smooth by Angle** | `Angle = 30°` |

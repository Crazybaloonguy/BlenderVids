# Blender 5.2 – Übung 02a: Erstes Loch in der Lochstrebe (Zylinder, Snapping, Normals & Merge)

- **Quelle:** `D:\BlenderVids\Video_2026-10-13_16-25-10.mp4`
- **Videodauer:** `00:18:57` (knapp 19 Minuten)
- **Erkannte Software-Version:** **Blender 5.2.0 LTS** (Fortsetzung von `uebung-001.blend`)
- **Ziel des Teils:** Integration des ersten mittleren Schraubenlochs in das Viertel-Bauteil aus Teil 1 – sauber verbunden ohne doppelte Vertices, mit korrigierten Flächen-Normalen und Vorbereiten des Übergangs zu *Subdivision Surface*.

> [!NOTE]
> **Einordnung im Kurs:** Dieses Video schließt direkt an Teil 1 an (der Ausgangszylinder liegt bereits mit `Z = +0.05 cm` in der Szene). Nach dem Schließen des ersten Lochs folgt im nächsten Video (`Video_2026-10-13_16-44-15`) die Umstellung auf Subdivision Surface und das weitere Loch-Layout.

---

## Inhaltsverzeichnis

1. [Zylinder als Bohrung anlegen & Viertelbogen freistellen (`[00:00:00]`)](#1-zylinder-als-bohrung-anlegen--viertelbogen-freistellen-000000)
2. [Strebe mit Loop Cut & Vertex Slide (`Shift + V`) anpassen (`[00:01:57]`)](#2-strebe-mit-loop-cut--vertex-slide-shift--v-anpassen-000157)
3. [Geometrie per Vertex Snapping (`Shift + Tab`) ausrichten (`[00:04:45]`)](#3-geometrie-per-vertex-snapping-shift--tab-ausrichten-000445)
4. [Doppelte Vertices per „Merge by Distance“ verschmelzen (`[00:07:09]`)](#4-doppelte-vertices-per-merge-by-distance-verschmelzen-000709)
5. [Loch-Umgebung mit `F` schließen & falsche Normals korrigieren (`[00:10:07]`)](#5-loch-umgebung-mit-f-schließen--falsche-normals-korrigieren-001007)
6. [Flächen zusammenführen & überflüssige Punkte mit `M → L` aufräumen (`[00:13:53]`)](#6-flächen-zusammenführen--überflüssige-punkte-mit-m--l-aufräumen-001353)
7. [Segment-Vergleich & Überleitung zu Subdivision Surface (`[00:16:10]`)](#7-segment-vergleich--überleitung-zu-subdivision-surface-001610)
8. [Shortcut- & Parameter-Cheat-Sheet](#8-shortcut---parameter-cheat-sheet)

---

## 1. Zylinder als Bohrung anlegen & Viertelbogen freistellen (`[00:00:00]`)

1. `[00:00:00]` Im **Edit Mode** (`Tab`) der bestehenden Lochstrebe (`Cube`) einen Zylinder einfügen (**Add → Cylinder** im Viewport-Header oder `Shift + A` → *Cylinder*) und sofort im Operator-Panel unten links (**Add Cylinder**) konfigurieren:
   - **Vertices:** `16` (ergibt 4 Segmente pro Viertelkreis – guter Kompromiss zwischen Rundung und sauberer Topologie)
   - **Radius:** `0.35 cm`
   - **Depth:** `0.1 cm` (entspricht genau der Dicke der Metallstrebe)
   - **Cap Fill Type:** `N-Gon`
   - **Align:** `3D Cursor` (Standardwert belassen, `Generate UVs` aktiv)
   - **Location Z:** `0.05 cm` (das Minus vor `-0.05 cm` entfernen, damit der Zylinder auf `Z = 0` aufsitzt statt unter den Boden zu ragen)
   - *Erwartetes Ergebnis:* Der 16-eckige Zylinder sitzt mittig am Ursprung genau bündig in der Streben-Dicke (`Z = 0` bis `0.1 cm`).

![Zylinder mit 16 Vertices als Bohrungs-Vorlage](screenshots/01_zylinder_16_vertices.jpg)

2. `[00:00:39]` Oben rechts in der Viewport-Kopfzeile das **Viewport Overlays**-Dropdown (Icon mit zwei überlappenden Kreisen) öffnen und im Bereich *Measurement* das Häkchen bei **Edge Length** entfernen, damit die Maßzahlen (`0.1 cm`, `0.137 cm`) das Mesh nicht verdecken.
3. `[00:00:47]` Oben links in den **Face Select**-Modus wechseln (`3` oder auf das 3. Icon mit dem ausgefüllten Quadrat neben *Edit Mode* klicken). Zuerst die **obere runde N-Gon-Deckelfläche** des Zylinders per `Linksklick` markieren und mit **`X` → Faces** löschen; danach die Ansicht per `Mittlere Maustaste` unter das Objekt drehen, die **untere runde Deckelfläche** ebenfalls per `Linksklick` markieren und mit **`X` → Faces** löschen.
   - *Erwartetes Ergebnis / Warum:* Ein offenes Loch braucht nur die senkrechte Zylinder-Innenwand; Deckelflächen würden die Bohrung wieder verschließen.
4. `[00:01:10]` Weiterhin im **Face Select**-Modus (`3`) alle **12 senkrechten Mantel-Faces der drei äußeren Quadranten** (alles außerhalb unseres positiven Viertels per `Linksklick` + `Shift + Linksklick` oder Box-Auswahl `B` markieren) auswählen und mit **`X` → Faces** entfernen.
   - *Erwartetes Ergebnis:* Nur die **4 senkrechten Wand-Segmente des Viertelbogens** bleiben im aktiven Quadranten stehen (`Verts: 0/18 | Edges: 0/24 | Faces: 0/8` in der Statusleiste).

![Viertelbogen des Lochs freigestellt](screenshots/02_viertel_zylinder_freigestellt.jpg)

---

## 2. Strebe mit Loop Cut & Vertex Slide (`Shift + V`) anpassen (`[00:01:57]`)

Bisher steckt der Viertelbogen des Lochs noch mitten in den geschlossenen Deck- und Bodenflächen der Strebe, ohne dass beide Mesh-Teile miteinander verbunden sind (`[00:01:29]`). Um die Strebe direkt vor dem Loch aufzutrennen und Platz für den Übergang zu schaffen:

1. `[00:02:00]` **`Strg + R`** (*Loop Cut*) drücken und mit der Maus über eine **Längskante der Strebe (Y-Richtung)** fahren, bis ein **gelber Querschnitt** quer über die gesamte Strebenbreite erscheint. Einmal linksklicken (bestätigt `1` Schnitt) und anschließend rechtsklicken bzw. linksklicken, um den neuen 4-Punkt-Ring (2 Vertices oben, 2 unten) zu platzieren.
2. `[00:02:51]`–`[00:04:22]` Im **Vertex Select**-Modus (`1`) **alle 4 Vertices des neuen Querschnitts** markiert lassen (unten rechts in der Statusleiste z. B. `Verts: 4/22`), **`Shift + V`** (*Vertex Slide*, alternativ zweimal `G`) drücken, den gesamten Ring entlang der Längskanten **bis knapp vor den äußeren Rand des Viertelzylinders** schieben und mit Linksklick bestätigen.
   - *Warum `Shift + V` statt normalem `G`?* Mit *Vertex Slide* gleiten die Punkte ausschließlich auf ihren bestehenden Kanten (`[00:03:18]`), sodass sich Breite und Winkel der Strebe nicht versehentlich verziehen.

![Loop Cut und Vertex Slide entlang bestehender Kanten](screenshots/03_vertex_slide_shift_v.jpg)

3. `[00:04:32]` In den **Face Select**-Modus (`3`) wechseln. Durch den Querschnitt sind Ober- und Unterseite jeweils in einen langen Bereich und ein kurzes Endstück direkt über/unter dem Loch geteilt.
   - Jetzt **nur die beiden kurzen Flächen (Deck- und Bodenfläche direkt über dem Lochbereich)** auswählen und mit **`X` → Faces** löschen – die äußere Seitenwand links bleibt dabei stehen, sodass das Mesh genau zum Viertelzylinder hin offen ist (wie im nächsten Screenshot zu sehen).

---

## 3. Geometrie per Vertex Snapping (`Shift + Tab`) ausrichten (`[00:04:45]`)

Jetzt müssen die offenen Endpunkte der Strebe exakt an den Viertelbogen des Lochs angedockt werden:

1. `[00:04:45]` Oben in der Mitte der 3D-Viewport-Kopfzeile direkt rechts neben dem **Magnet-Symbol** (*Snap*) das **Snapping-Dropdown** öffnen:
   - Unter **Snap to** (bzw. *Snap Target*) auf **Vertex** umstellen (Eckpunkt-Symbol).
   - **Snap Base** auf **Closest** belassen (Standardwert).
   - *Warum?* Damit richtet Blender verschobene Punkte exakt auf bestehende Eckpunkte aus, statt frei im Raum zu schätzen.
2. `[00:05:09]` Im **Edit Mode** in den **Vertex Select**-Modus (`1` oder 1. Icon oben links) wechseln. Die **4 offenen Rand-Vertices an der abgeschnittenen Strebenkante** auswählen (`Linksklick` + `Shift + Linksklick` auf alle 4 Eckpunkte: die **2 Vertices oben** und die **2 Vertices unten** an der offenen Schnittkante).
3. `[00:05:30]`–`[00:05:46]` **`G`** (*Grab*) und direkt **`Y`** drücken, um die Bewegung auf die globale **Y-Achse** zu beschränken (im Viewport-Header erscheint `along global Y`). Während des Verschiebens **`Shift + Tab`** drücken, falls der Magnet oben noch deaktiviert war (das Magnet-Symbol leuchtet blau auf), den Mauszeiger genau auf den **End-Vertex des Viertelbogens an der Y-/Streben-Kante** führen, bis dort der orange Snap-Rahmen einrastet, und per **`Linksklick`** bestätigen.
   - *Erwartetes Ergebnis:* Alle 4 ausgewählten Punkte übernehmen exakt dieselbe Y-Koordinate wie das Ende des Viertelbogens (`[00:05:55]`); an der vorderen Strebenkante liegen nun oben und unten je ein Streben-Vertex und ein Loch-Vertex deckungsgleich übereinander.

![Vertex Snapping mit G und Y](screenshots/04_snapping_g_y_shift_tab.jpg)

---

## 4. Doppelte Vertices per „Merge by Distance“ verschmelzen (`[00:07:09]`)

Durch das Snapping liegen nun an Ober- und Unterseite jeweils zwei Vertices exakt aufeinander, sind aber logisch noch nicht verschweißt (`[00:06:13]`). Unverbundene Kanten lassen beim Rendern Licht durchscheinen und verhindern ein „wasserdichtes“ Mesh (z. B. für 3D-Druck, `[00:09:22]`–`[00:09:51]`).

1. `[00:07:09]` Im **Edit Mode** (am besten im **Vertex Select**-Modus `1`) mit **`A`** das komplette Mesh auswählen (alle Vertices leuchten orange).
2. `[00:07:27]`–`[00:08:15]` Im Menü oben **Mesh → Clean Up → Merge by Distance** anklicken (oder über die Suche per `F3` / `Leertaste` → `Merge by Distance` eintippen und mit `Enter` ausführen).
3. `[00:08:25]` Unten in der Statusleiste erscheint die Bestätigung **`Removed 2 vertices`** (danach stehen dort `Verts: 18/18 | Edges: 27/27 | Faces: 9/9`). Unten links im Operator-Panel **Merge by Distance** prüfen:
   - **Merge Distance:** `0.01 cm`
   - **Centroid Merge:** aktiviert (Häkchen gesetzt; `Unselected` und `Sharp Edges` aus)
4. `[00:08:58]` *Gegenprüfung:* Mit `Alt + A` (oder Klick ins Leere) deselektieren, einen der verschweißten Punkte am Übergang zwischen Strebenkante und Lochbogen per `Linksklick` markieren, kurz **`G`** drücken und die Maus leicht bewegen – anschließend mit **`Esc`** (oder `Rechtsklick`) abbrechen.
   - *Erwartetes Ergebnis:* Bewegen sich beim Test beide angrenzenden Kanten (Strebe und Lochbogen) gemeinsam als verbundenes Eck mit, sind die Punkte sauber verschweißt.

![Merge by Distance entfernt 2 doppelte Vertices](screenshots/05_merge_by_distance_cleanup.jpg)

---

## 5. Loch-Umgebung mit `F` schließen & falsche Normals korrigieren (`[00:10:07]`)

1. `[00:10:07]` Im **Edit Mode** (`Vertex Select` `1`) auf der **Oberseite** alle offenen Rand-Vertices rund um das Loch-Viertel per `Linksklick` + `Shift + Linksklick` markieren – das sind die **5 oberen Vertices des Viertelbogens** plus der **gegenüberliegende obere Eck-Vertex an der offenen Strebenkante** – und **`F`** drücken, um die obere Lücke mit einer Fläche zu schließen.
2. `[00:10:26]` Die Ansicht mit der `Mittleren Maustaste` unter das Bauteil drehen, auf der **Unterseite** exakt dieselben **6 Rand-Vertices** (5 untere Bogen-Vertices + gegenüberliegender unterer Streben-Eck-Vertex) per `Linksklick` + `Shift + Linksklick` auswählen und erneut **`F`** drücken.
   - *Erwartetes Ergebnis:* Das Viertel ist oben und unten vollständig geschlossen (auf der Oberseite fällt zunächst jedoch eine zu dunkle Fläche auf).

![Geschlossenes Loch mit dunkler Fläche durch invertierte Normals](screenshots/06_loch_geschlossen_normals_fehler.jpg)

### Problem erkennen & beheben: Falsche Normalen-Richtung (`[00:11:01]`)

Auf der neu erzeugten Oberseite fällt sofort eine deutlich **dunklere, blaugraue Schattierung** auf (`[00:11:21]`, sichtbar im Screenshot oben). Das ist im **MatCap**-Shading das typische Warnsignal für eine nach innen gedrehte **Flächen-Normale** (Vorder- und Rückseite der Fläche sind vertauscht).

1. `[00:12:30]` Im **Edit Mode** (`Tab`, falls man zur Kontrolle im Object Mode war) mit **`A`** das gesamte Mesh auswählen und **`Shift + N`** drücken – alternativ im Menü **Mesh → Normals → Recalculate Outside** wählen (für einzelne verdrehte Flächen gäbe es dort auch *Flip*).
2. `[00:12:45]` Die dunkle Verfärbung auf der Oberseite verschwindet sofort; alle Flächen werden gleichmäßig hell schattiert (`Verts: 0/18 | Faces: 0/11`).
3. `[00:13:07]` *Kontroll-Tipp:* Oben rechts in der Viewport-Kopfzeile das **Viewport Overlays**-Dropdown (zwei überlappende Kreise) öffnen und ganz unten bei **Normals** das mittlere Icon **Display Normals (Face)** (Würfel mit kleinem Flächen-Strich) anklicken. Zeigen alle Striche nach **außen** vom Mesh weg, stimmt die Ausrichtung; zeigen welche ins Innere, erneut `A` → `Shift + N` ausführen.

![Korrigierte Flächen-Normalen nach Recalculate Outside](screenshots/07_normals_recalculate_outside.jpg)

---

## 6. Flächen zusammenführen & überflüssige Punkte mit `M → L` aufräumen (`[00:13:53]`)

An der ehemaligen Schnittstelle liegen noch zwei getrennte Flächen sowie zwei nicht mehr benötigte Hilfspunkte auf der durchgehenden Außenkante:

1. `[00:13:55]` Im **Edit Mode** in den **Face Select**-Modus (`3`) wechseln. Auf der **Oberseite** die beiden benachbarten Teilflächen (die lange Streben-Deckfläche und die neu geschlossene Fläche am Viertelloch) per `Linksklick` + `Shift + Linksklick` markieren und **`F`** drücken, um sie zu einer gemeinsamen Oberseiten-Fläche zu verschmelzen (`[00:14:01]`, Statusleiste: `Faces: 1/9`).
2. `[00:14:03]` Ansicht mit `Mittlere Maustaste` nach unten drehen, auf der **Unterseite** ebenfalls beide angrenzenden Bodenflächen per `Linksklick` + `Shift + Linksklick` markieren und mit **`F`** zu einer Fläche verbinden (`Faces: 0/8`).

![Flächen oben und unten mit F zusammenführen](screenshots/08_faces_verbinden_f.jpg)

3. `[00:14:10]` Zurück in den **Vertex Select**-Modus (`1`) wechseln. Auf der gegenüberliegenden durchgehenden Kante liegen jetzt noch **zwei überflüssige Hilfs-Vertices** (einer oben, einer unten). *Achtung:* Löscht man sie mit `X → Vertices`, reißt das Mesh auf (`[00:14:23]`).
4. `[00:14:45]`–`[00:15:30]` Auf der **Oberseite** genau in dieser Klick-Reihenfolge vorgehen:
   - **Zuerst** den überflüssigen inneren Hilfs-Vertex auf der Oberkante per **`Linksklick`** markieren (er wird orange).
   - **Zuletzt** mit **`Shift + Linksklick`** den benachbarten **äußeren Eck-Vertex** an derselben Kante auswählen – dieser aktive Zielpunkt muss **weiß** leuchten!
   - **`M`** (*Merge*) drücken und **`L`** (**At Last**) wählen (unten links erscheint das Panel `Merge → Type: At Last`).
5. `[00:15:38]` Denselben Ablauf auf der **Unterseite** wiederholen: zuerst den unteren überflüssigen Hilfs-Vertex per `Linksklick` wählen, dann mit `Shift + Linksklick` den unteren äußeren Eck-Vertex **als letzten** (leuchtet **weiß**) markieren und **`M` → `L`** (*At Last*) bestätigen.
   - *Erwartetes Ergebnis / Warum `M → L`?* Beide Hilfspunkte wandern exakt auf die jeweiligen Eckpunkte und behalten alle Kantenverbindungen bei, ohne Löcher zu reißen (`Verts: 1/16 | Edges: 0/24 | Faces: 0/8`).

![Überflüssige Punkte mit M -> At Last verschmelzen](screenshots/09_merge_at_last_m_l.jpg)

---

## 7. Segment-Vergleich & Überleitung zu Subdivision Surface (`[00:16:10]`)

1. `[00:16:14]` Mit **`Tab`** in den **Object Mode** wechseln, um das per *Mirror*-Modifier vollständig gespiegelte Objekt mit dem fertigen Mittelloch zu prüfen.
2. `[00:16:36]` Rechts in den **Properties** im Tab **Modifiers** (blaues Schraubenschlüssel-Symbol) beim **Bevel**-Modifier den Wert **Segments** testweise von `16` auf **`8`** reduzieren, damit die äußere Rundung dieselbe geringe Auflösung wie das Loch besitzt.
3. `[00:16:50]` Im 3D-Viewport per **`Rechtsklick`** auf das Objekt klicken und im Kontextmenü **Shade Flat** wählen (unten links erscheint das Operator-Panel *Shade Flat* mit aktiviertem `Keep Sharp Edges`).
   - *Erwartetes Ergebnis:* Ohne *Smooth Shading* sieht man die echte eckige Facettierung sowohl am äußeren Rand (`8` Segmente) als auch am Loch (`16` Zylinder-Vertices bzw. `4` pro Viertel).
4. `[00:17:44]`–`[00:18:57]` Fazit des Kurses: Für weit entfernte Hintergrundobjekte genügt diese Auflösung; für ein Hauptobjekt wirkt das Loch jedoch zu kantig (`[00:18:01]`), und manuelles Nachmodellieren höherer Segmentzahlen ist aufwendig und fehleranfällig (`[00:18:27]`). Deshalb folgt im nächsten Schritt der **Subdivision Surface Modifier** (*Catmull-Clark*).

![Fertiges erstes Loch im Object Mode mit Mirror und Segment-Vergleich](screenshots/10_ergebnis_object_mode_vergleich.jpg)

---

## 8. Shortcut- & Parameter-Cheat-Sheet

| Shortcut / Menü | Funktion |
| :--- | :--- |
| `Shift + V` | **Vertex Slide** (Punkt nur entlang bestehender Kanten verschieben) |
| `Shift + Tab` | **Snapping** im Viewport ein-/ausschalten (Ziel z. B. auf *Vertex* stellen) |
| `G` → `Y` | Ausgewählte Elemente nur entlang der **Y-Achse** verschieben |
| `Mesh → Clean Up → Merge by Distance` | Doppelte/übereinanderliegende Punkte innerhalb der *Merge Distance* verschweißen |
| `F` | Ausgewählte Vertices/Edges zu einer Fläche schließen oder Nachbarflächen verbinden |
| `Shift + N` (*Recalculate Outside*) | Flächen-Normalen automatisch nach außen ausrichten (behebt dunkle Shading-Fehler) |
| `M` → `L` (*Merge → At Last*) | Ausgewählte Punkte auf den zuletzt markierten (weißen) Punkt verschmelzen |

### Parameter des Loch-Zylinders

| Einstellung | Wert |
| :--- | :--- |
| **Vertices** | `16` |
| **Radius** | `0.35 cm` |
| **Depth** | `0.1 cm` |
| **Cap Fill Type** | `N-Gon` |
| **Location Z** | `0.05 cm` |
| **Merge Distance** | `0.01 cm` (*Centroid Merge*) |

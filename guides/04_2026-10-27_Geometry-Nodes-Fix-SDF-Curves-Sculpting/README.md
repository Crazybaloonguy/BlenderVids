# Blender 5.2 – Teil 4: Geometry-Nodes-Fehlerbehebung, SDF-Voxels, Curves & Sculpting

- **Quelle:** `D:\BlenderVids\Video_2026-10-27_15-48-10.mp4`
- **Videodauer:** `03:10:28` (inkl. ca. 10 Minuten Vorlauf bis `[00:09:42]` und ca. 24 Minuten Pause von `[01:23:11]` bis `[01:46:58]`)
- **Erkannte Software-Version:** **Blender 5.2.0 LTS** (Fortsetzung von `uebung-001.blend`)
- **Ziel des Teils:** Die verbliebenen Topologie- und Shading-Fehler am parametrischen **Geometry-Nodes**-Bauteil beheben (störende Innen-Faces entfernen, `Resolution` und *Weighted Normals* sauber abstimmen) und anschließend **drei weitere Modellierungsansätze** kennenlernen: **SDF/Voxel-Modeling** in Geometry Nodes, **Bézier-Curves** (*Extrude*, *Bevel*, *Profile*) sowie **Sculpting** (*Multiresolution*, Brushes, *Dyntopo* & *Remesh*).

> [!NOTE]
> **Einordnung im Kurs:** Bis `[00:09:42]` gibt es keinen Unterrichtsinhalt (Vorlauf/Audio-Check bis `[00:10:26]`). Von `[00:10:26]` bis `[01:23:11]` wird das Geometry-Nodes-Setup der Lochstrebe aus der Vorwoche bereinigt. Von `[01:23:11]` bis `[01:46:58]` ist Pause. Nach der Pause folgt bis `[01:50:12]` eine kurze Teilnehmer-Fehlersuche (`No curve selected` im Array-Setup) sowie ein Render-Vergleich. Danach folgen die drei neuen Modellierungsthemen: **SDF-Voxels** (`[01:53:40]`–`[02:16:57]`), **Curves** (`[02:17:32]`–`[02:42:53]`) – gefolgt von organisatorischen Hinweisen zu Ilias, Abgaben, Benotung und Materialpflicht (`[02:42:53]`–`[02:43:42]`) – und **Sculpting** (`[02:44:00]`–`[03:09:46]`).

---

## Inhaltsverzeichnis

1. [Problemanalyse am Geometry-Nodes-Modell (`[00:10:26]`)](#1-problemanalyse-am-geometry-nodes-modell-001026)
2. [Innen-Faces in „Outer Parts“ über Intersecting Edges löschen (`[00:25:21]`)](#2-innen-faces-in-outer-parts-über-intersecting-edges-löschen-002521)
3. [Innen-Faces in „Inner Parts“ & „Outer Parts“ mit Normal Selection entfernen (`[00:32:18]`)](#3-innen-faces-in-inner-parts--outer-parts-mit-normal-selection-entfernen-003218)
4. [Übergangskante bei Resolution 64 & Shading mit „Set Shade Smooth“ + „Weighted Normal“ fixen (`[01:09:36]`)](#4-übergangskante-bei-resolution-64--shading-mit-set-shade-smooth--weighted-normal-fixen-010936)
5. [Nach der Pause: Render-Vergleich & Einstieg in SDF / Voxel-Modeling (`[01:46:58]`)](#5-nach-der-pause-render-vergleich--einstieg-in-sdf--voxel-modeling-014658)
6. [SDF-Workflow in Geometry Nodes: Cube, UV Sphere, Boolean & Fillet (`[01:55:56]`)](#6-sdf-workflow-in-geometry-nodes-cube-uv-sphere-boolean--fillet-015556)
7. [Curves: Bézier-Kurven, Cyclic, Extrude, Bevel & Profile (`[02:17:32]`)](#7-curves-bézier-kurven-cyclic-extrude-bevel--profile-021732)
8. [Offene Curves für Rohre/Kabel mit „Fill Caps“ (`[02:39:32]`)](#8-offene-curves-für-rohrekabel-mit-fill-caps-023932)
9. [Sculpting-Grundlagen: Multiresolution-Modifier & Pinsel (`[02:44:00]`)](#9-sculpting-grundlagen-multiresolution-modifier--pinsel-024400)
10. [Sculpting-Optimierung: Dyntopo, Remesh-Modifier & Abschlussüberblick (`[03:01:14]`)](#10-sculpting-optimierung-dyntopo-remesh-modifier--abschlussüberblick-030114)
11. [Shortcut- & Parameter-Cheat-Sheet](#11-shortcut---parameter-cheat-sheet)

---

## 1. Problemanalyse am Geometry-Nodes-Modell (`[00:10:26]`)

Aus der vorherigen Sitzung sind im *Layout*-Workspace (*3D Viewport → Object Mode*, Objekt **`Plane`** im *Outliner* ausgewählt) am prozeduralen Bauteil zwei Fehler übrig geblieben (`[00:11:04]`):

1. **Versteckte Innen-Faces an den Nahtstellen:** Drücke im *3D Viewport* **`Alt + Z`** für den **X-Ray**-Modus (oder erstelle probeweise eine Kopie von `Plane`, wende im *Properties → Modifiers*-Tab beim `GeometryNodes`-Modifier über das Dropdown **`Apply`** an, wechsle mit **`Tab`** in den *Edit Mode*, aktiviere mit **`3`** *Face Select*, markiere eine obere Deckfläche per **`Linksklick`** und lösche sie mit **`X` → `Faces`**, `[00:11:23]`–`[00:13:05]`). Zwischen den äußeren Halbkreisen (*Outer Parts*) und den duplizierten Mittelstücken (*Inner Parts*) sitzen geschlossene Zwischenwände im Inneren des Meshs.
2. **Unebene Schattierung auf flachen Flächen:** Trotz eigentlich ebener Ober- und Unterseiten wirken die Flächen im Viewport (*Material Preview* / *Rendered*) schattiert und zeigen schräge Lichtstreifen und Übergangslinien an den Lochrändern (`[00:13:05]`–`[00:13:23]`).

![Sichtbare Nahtartefakte und unebenes Shading am Ausgangsmodell](screenshots/01_xray_innenfaces_problem.jpg)

### Diagnose im Node-Tree (`[00:13:34]`)

1. `[00:15:56]` Oben in der Workspace-Leiste in den **Geometry Nodes**-Workspace wechseln (Objekt **`Plane`** bleibt ausgewählt, sodass unten der Node-Tree `Plane > GeometryNodes > Geometry Nodes` geöffnet ist). Auf die Untergruppe **`NodeGroup`** (*Outer Parts*) einen **Doppelklick mit `Linksklick`** ausführen (oder selektieren und **`Tab`** drücken), um in `Plane > GeometryNodes > Geometry Nodes > NodeGroup` zu wechseln.
2. Mit **`Shift + A → Output → Viewer`** einen **Viewer**-Node am Gruppenende anlegen (alternativ **`Strg + Shift + Linksklick`** auf **`Join Geometry`**) und den **`Geometry`**-Ausgang von **`Join Geometry`** in den **`Geometry`**-Eingang des **`Viewer`**-Nodes ziehen.
   - *Sichtbares Ergebnis / Warum:* Im *3D Viewport* und im *Spreadsheet*-Editor oben links (`Viewer Data → Mesh → Vertex / Edge / Face`) isolierst du exakt die Geometrie dieser Teilgruppe – am geraden Schnittende des Halbkreises ist die unerwünschte geschlossene Endfläche sofort sichtbar (`[00:16:23]`).
3. `[00:16:31]` Beide Teilgruppen (`NodeGroup` und `NodeGroup.001`) erzeugen an ihren Kontaktstellen eigene End-Faces. Werden sie anschließend im Haupt-Tree per **Mesh Boolean** (`Union`) oder **Merge by Distance** zusammengeführt, bleiben überzählige Innenflächen zurück (`[00:17:22]`–`[00:17:53]`).
4. `[00:18:24]`–`[00:19:16]` Auch das Umschalten des `Solver`-Dropdowns im **`Mesh Boolean`**-Node zwischen **`Manifold`** (schnell), **`Exact`** (genau, langsam) und **`Float`** behebt diese Selbstüberschneidungen (*Self-Intersections*) nicht.

![Outer Parts Gruppe mit Viewer-Node zur Diagnose der Innenfläche](screenshots/02_viewer_outer_parts_face.jpg)

---

## 2. Innen-Faces in „Outer Parts“ über Intersecting Edges löschen (`[00:25:21]`)

Statt zu versuchen, doppelte Flächen erst ganz am Ende über ein zweites *Merge by Distance* zu verschmelzen (was bei feiner `Resolution` schnell Punkte zerstört, `[00:15:18]`), werden die unerwünschten Kontakt-Faces direkt in den jeweiligen Teilgruppen gelöscht:

1. `[00:25:21]` Im Geometry-Nodes-Editor innerhalb von **`NodeGroup`** (*Outer Parts*) über **`Shift + A → Geometry → Delete Geometry`** einen **`Delete Geometry`**-Node direkt hinter dem **ersten `Mesh Boolean`** (`Difference`, Solver **`Manifold`** – also genau dem Boolean, der den Zylinder mit einem Cube halbiert) einfügen.
2. Im **`Delete Geometry`**-Node das obere Domain-Dropdown auf **`Face`** und das zweite Mode-Dropdown auf **`All`** stellen (wichtig: nicht `Point` oder `Edge` wählen, da sonst auch Deck- oder Seitenflächen gelöscht werden).
3. `[00:29:23]`–`[00:31:15]` Die Sockets des **ersten `Mesh Boolean` (`Difference`)** wie folgt verbinden:
   - **`Mesh`**-Ausgang von `Mesh Boolean` → **`Geometry`**-Eingang von `Delete Geometry`.
   - Lila Rauten-Ausgang **`Intersecting Edges`** von `Mesh Boolean` → **`Selection`**-Eingang von `Delete Geometry` (`[00:29:57]`).
   - *Warum genau der erste Boolean?* Nur dieser Schnitt erzeugt exakt das eine gerade Schnitt-Face an der offenen Seite des Halbkreises (`[00:31:10]`–`[00:31:50]`). Der zweite Boolean (das Mittelloch) liefert hingegen Kanten, die bei `Face` nichts oder bei `Edge` die falschen Flächen löschen (`[00:28:53]`–`[00:29:27]`).
4. `[00:31:55]` Zuerst den **`Geometry`**-Ausgang von `Delete Geometry` über den **`Viewer`** (`Geometry`) im *3D Viewport* kontrollieren (der Halbkreis ist an der Schnittfläche nun offen), anschließend den **`Viewer`**-Node per **`Linksklick` + `X`** löschen und den **`Geometry`**-Ausgang von **`Delete Geometry`** direkt in **`Mesh 1`** des nachfolgenden Loch-`Mesh Boolean` stecken.

![Delete Geometry mit Intersecting Edges entfernt das Schnitt-Face in Outer Parts](screenshots/03_outer_parts_delete_geometry_intersecting.jpg)

---

## 3. Innen-Faces in „Inner Parts“ & „Outer Parts“ mit Normal Selection entfernen (`[00:32:18]`)

In **`NodeGroup.001`** (*Inner Parts* – aus `NodeGroup` per **`Tab`** herausgehen und per **Doppelklick mit `Linksklick`** auf **`NodeGroup.001`** wechseln) wird ein `Cube` mit zwei Zylindern per Boolean verschnitten (`[00:32:42]`–`[00:32:51]`). Da die zu entfernenden Seitenflächen in `±X`-Richtung nicht aus einem Boolean-Schnitt stammen, greift *Intersecting Edges* hier nicht (`[00:34:18]`).

Nach einem kurzen Test mit einem `Grid` + `Extrude Mesh` (`[00:39:38]`–`[00:48:10]`, zu viele Nodes und löscht angrenzende Kanten) nutzt der Kurs einen deutlich saubereren Trick über die **Flächennormalen** (`[00:48:55]`–`[00:50:15]`):

### Schritt A: Prinzip von „Normal Selection“ verstehen (`[00:50:15]`)

1. `[00:51:11]` Innerhalb von **`NodeGroup.001`** über **`Shift + A`** (Suche) einen **`Normal Selection`**-Node und mit **`Shift + A → Geometry → Delete Geometry`** einen **`Delete Geometry`**-Node hinzufügen; letzteren auf Domain **`Face`** und Mode **`All`** stellen.
2. `[00:51:40]`–`[00:52:16]` Im **`Normal Selection`**-Node die **`Direction`** von Standard (`Z = 1.000`) auf **`X = 1.000`**, **`Y = 0.000`**, **`Z = 0.000`** ändern und den **`Threshold`** zunächst auf `5°` belassen. Den **`Selection`**-Ausgang von `Normal Selection` in den **`Selection`**-Eingang von `Delete Geometry` stecken.
   - *Sichtbares Ergebnis / Warum:* Zum Testen am `Cube` → `Delete Geometry` → `Viewer` siehst du, dass `Normal Selection` gezielt das Face auswählt, dessen Flächennormale innerhalb des angegebenen Winkel-Schwellwerts (*Threshold*) in `+X`-Richtung zeigt (`[00:55:08]`–`[00:55:20]`). *(Hinweis: Direkt hinter dem `Cube` platziert meldet der nachfolgende `Mesh Boolean` jedoch `Errors (1): Input 0 was not manifold`, weil der Würfel nun offen ist.)*

![Normal Selection Node wählt gezielt Faces nach Normalenrichtung aus](screenshots/04_normal_selection_node_test.jpg)

### Schritt B: In „Inner Parts“ nach den Booleans anwenden (`[00:54:20]`)

1. `[00:53:57]`–`[00:54:40]` Wichtig: **`Delete Geometry`** daher **nicht** direkt nach dem `Cube` belassen (`[00:53:57]`), sondern **ganz ans Ende von `NodeGroup.001`** hinter alle `Mesh Boolean`-Nodes und hinter **`Join Geometry`** setzen (`Join Geometry → Geometry` in `Delete Geometry → Geometry`, und `Delete Geometry → Geometry` in `Group Output → Geometry`, `[01:02:30]`–`[01:02:55]`).
2. `[00:56:07]`–`[01:02:04]` Im **`Normal Selection`**-Node den **`Threshold`** von `5°` auf **`1°`** reduzieren (`Direction` bleibt `X = 1.000, Y = 0.000, Z = 0.000`).
   - *Sichtbares Ergebnis / Warum:* Bei hoher Loch-Auflösung (`Resolution = 64`) nähern sich die kleinen Zylinder-Segmente innen ebenfalls der `±X`-Richtung an und würden bei `5°` oder `20°` versehentlich mitgelöscht (`[00:55:25]`–`[00:56:17]`). Die Außenwände stehen hingegen exakt im `90°`-Winkel (`1°` entfernt sicher nur die eine `+X`-Stirnfläche).

![Delete Geometry mit Normal Selection in Inner Parts nach den Booleans](screenshots/05_inner_parts_delete_normal_x.jpg)

### Schritt C: Haupt-Tree bereinigen (`Join Geometry` & `Realize Instances`, `[00:58:26]`)

1. `[00:59:39]`–`[00:59:56]` Per **`Tab`** (oder Klick auf `Geometry Nodes` in der Breadcrumb-Leiste oben links im Node-Editor) zurück in den Haupt-Tree wechseln. Den mittleren **`Mesh Boolean` (`Union`)** per `Linksklick` markieren und mit **`Strg + X`** (*Dissolve*) entfernen; anschließend beide Stränge (`NodeGroup` und `Transform Geometry` der `Inner Parts`) über **`Shift + A → Geometry → Join Geometry`** zusammenführen (beide in den grünen **`Geometry`**-Multi-Eingang).
   - *Warum?* Da die inneren Kontaktflächen bereits gelöscht wurden, ist kein langsames/fehleranfälliges Boolean-Union mehr nötig (`[00:58:29]`–`[00:59:35]`).
2. `[01:06:11]`–`[01:06:55]` Hinter **`Join Geometry`** über **`Shift + A → Instances → Realize Instances`** unbedingt einen **`Realize Instances`**-Node schalten (`Join Geometry → Geometry` in `Realize Instances → Geometry`, Checkbox **`Realize All`** aktiv, `Depth: 0`) und dessen **`Geometry`**-Ausgang in **`Merge by Distance`** (`Mode: All`, **`Distance: 0.01 cm`**) stecken.
   - *Sichtbares Ergebnis / Warum:* Die Array-Kopien aus `Inner Parts` sind zunächst Instanzen – erst nach der Umwandlung in echte Mesh-Geometrie verschmilzt `Merge by Distance` die Nahtpunkte zwischen allen Modulen sauber (`[01:06:11]`–`[01:06:45]`).

![Realize Instances vor Merge by Distance (0.01 cm) im Haupt-Tree](screenshots/06_realize_instances_merge_distance.jpg)

### Schritt D: Auch die zweite Seite (`-X`) in „Outer Parts“ öffnen (`[01:07:32]`)

1. `[01:07:49]`–`[01:08:50]` Im *3D Viewport* per **`Alt + Z`** (*X-Ray*) kontrollieren: Eine Seite der `Outer Parts` (das gespiegelte Endstück) ist noch geschlossen. Deshalb im Node-Editor wieder per Doppelklick in **`NodeGroup`** wechseln und hinter das bestehende Paar (`Normal Selection` mit `X = 1.000`, `Threshold: 1°` → `Delete Geometry`) ein **zweites Paar** in Reihe vor `Group Output` einfügen:
   - **`Normal Selection`** mit **`Direction: X = -1.000, Y = 0.000, Z = 0.000`** und **`Threshold: 1°`** (`Selection` → `Selection` des zweiten `Delete Geometry`).
   - **`Delete Geometry`** auf **`Face`** / **`All`** (`Geometry` von `Delete Geometry 1` → `Geometry` von `Delete Geometry 2` → `Group Output`, `[01:08:30]`–`[01:09:22]`).
2. `[01:09:24]`–`[01:09:36]` Temporären **`Viewer`** per `X` löschen, mit **`Tab`** zurück in den Haupt-Tree gehen und im *3D Viewport* (`Alt + Z`) prüfen: Alle störenden Innenwände sind verschwunden, die Strebe ist innen komplett hohl und nahtlos verbunden.

![Beide X-Richtungen (+1 und -1) per Normal Selection und Delete Geometry in Outer Parts geöffnet](screenshots/07_outer_parts_beide_x_seiten_delete.jpg)

---

## 4. Übergangskante bei Resolution 64 & Shading mit „Set Shade Smooth“ + „Weighted Normal“ fixen (`[01:09:36]`)

### Problem 1: Harte Kante am Lochübergang bei `Resolution = 64` (`[01:09:36]`)

1. `[01:11:43]`–`[01:13:45]` Im *3D Viewport* zeigt sich am linken Endloch bei `Resolution = 64` noch eine einzelne harte Shading-Kante. Ungerade Werte (`63`) führen im Aufbau zu Mesh-Fehlern, bei **`Resolution = 62`** verschwindet die Kante jedoch rückstandslos.
2. `[01:14:40]`–`[01:15:07]` Rechts im **Properties**-Editor im Tab **Modifiers** (Schraubenschlüssel-Icon) beim **`GeometryNodes`**-Modifier von `Plane` auf das Feld **`Resolution`** klicken (`64`), **`62`** eintippen und mit **`Enter`** bestätigen. *(Hinweis: Keinen zusätzlichen `Subdivision Surface`-Node in Geometry Nodes einfügen, da dieser an den Löchern unerwünschte Verformungen erzeugt, `[01:14:01]`–`[01:14:30]`.)*

![Sauberer Übergang bei Resolution 62 im Geometry-Nodes-Modifier](screenshots/08_resolution_62_uebergang_sauber.jpg)

### Problem 2: Unebene Streifen auf ebenen Flächen mit „Weighted Normal“ beheben (`[01:15:08]`)

1. `[01:16:28]`–`[01:16:50]` Im Haupt-Node-Tree (`Plane > GeometryNodes > Geometry Nodes`) hinter **`Merge by Distance`** zwei **`Set Shade Smooth`**-Nodes (`Shift + A → Mesh → Write → Set Shade Smooth`) hintereinander vor die restliche Pipeline/Ausgabe schalten (siehe auch Screenshot `06` & `08`):
   - Erster **`Set Shade Smooth`**: Domain auf **`Edge`** schalten, Checkbox **`Shade Smooth`** aktivieren (`Merge by Distance → Geometry` in `Geometry`).
   - Zweiter **`Set Shade Smooth`**: Domain auf **`Face`** schalten, Checkbox **`Shade Smooth`** aktivieren (`Mesh` von Node 1 in `Geometry` von Node 2).
   - *Warum beide `Set Shade Smooth`?* Damit werden alte Shading-/Crease-Informationen aus den Booleans zurückgesetzt und das komplette Mesh einheitlich weich geschaltet (`[01:17:45]`–`[01:18:54]`).
2. `[01:19:08]`–`[01:20:35]` Anschließend rechts in **Properties → Modifiers** über **`Add Modifier → Normals → WeightedNormal`** einen **`WeightedNormal`**-Modifier hinzufügen und ihn am Griff (`⋮⋮` oben rechts im Modifier-Header) per Drag-and-Drop **über (vor)** den bestehenden **`Smooth by Angle`**-Modifier (`Angle: 30°`, `Ignore Sharpness` deaktiviert) ziehen. Folgende Einstellungen setzen/prüfen:
   - **`Weighting Mode`**: `Face Area`
   - **`Weight`**: `50`
   - **`Threshold`**: `0.01` (`Keep Sharp` und `Face Influence` aus)
   - *Sichtbares Ergebnis / Warum:* Der Modifier gewichtet die Vertex-Normalen anhand der Flächengröße (*Face Area*) – die großen ebenen Deckflächen dominieren über die schmalen Bevel-/Randflächen und erscheinen absolut plan ohne schräge Streifen (`[01:19:30]`–`[01:20:41]`).

![Set Shade Smooth in Geometry Nodes kombiniert mit dem WeightedNormal-Modifier](screenshots/09_set_shade_smooth_weighted_normal.jpg)

---

## 5. Nach der Pause: Render-Vergleich & Einstieg in SDF / Voxel-Modeling (`[01:46:58]`)

- `[01:46:58]`–`[01:50:12]` **Kurze Teilnehmer-Frage nach der Pause (`[01:23:11]`–`[01:46:58]`):** Bei einer Fehlermeldung *„No curve selected“* im `Array`-Setup eines Teilnehmers stimmen die sichtbaren Einstellungen (`Line`), sodass vermutlich ein interner Datei-/Blender-Fehler vorliegt.
- `[01:50:17]`–`[01:51:04]` **Render-Vergleich:** Im *3D Viewport* über **`Z` → `Rendered`** (oder das *Viewport Shading: Rendered*-Icon oben rechts) den Render-Modus einschalten. Bei **`Plane`** (mit grünem Metall-Material `Material.001`, `Holes: 5`, `Hole ratio (%): 35.000`, `Resolution: 62`) zeigt das An- und Ausschalten des Monitor-Icons (*Show in Viewport*) am **`WeightedNormal`**-Modifier den direkten Effekt: aktiv = spiegelglatte, plane Fläche; inaktiv = deutliche schräge Lichtstreifen.

![Gerenderte Ansicht der glatten, planen Oberfläche durch WeightedNormal](screenshots/10_rendered_vergleich_weighted_normal.jpg)

- `[01:53:40]`–`[01:55:36]` **Ausblick & neues Thema – SDF-Nodes (Blender 5.x):** Blender bietet seit Version 5.x sogenannte **SDF-Nodes** (*Signed Distance Field*, konzeptionell ähnlich wie **Voxel** / volumetrische Pixel). Statt Oberflächen-Polygone direkt zu verschneiden, wird ein Körper als 3D-Volumenraster beschrieben und erst ganz am Ende wieder in ein Mesh zurückgerechnet (`[01:54:56]`–`[01:55:36]`).

---

## 6. SDF-Workflow in Geometry Nodes: Cube, UV Sphere, Boolean & Fillet (`[01:55:56]`)

Zum Testen im *3D Viewport → Object Mode* per **`Shift + A → Mesh → Plane`** ein neues Objekt (`Plane.002`, später im Outliner `SDF`) anlegen, mit **`G`** aus dem Weg schieben, in **Properties → Modifiers → `Add Modifier → Geometry Nodes`** klicken, mit **New** einen frischen Baum (`Geometry Nodes.002`) erzeugen und im **Geometry Nodes**-Workspace öffnen (`[01:54:10]`–`[01:55:52]`):

1. `[01:55:56]`–`[01:57:02]` Den **`Group Input`**-Node trennen/löschen (`Linksklick` + `X`) und über **`Shift + A → Mesh → Primitives → Cube`** einen **`Cube`**-Node anlegen: **`Size X: 5 cm`**, **`Y: 1 cm`**, **`Z: 0.1 cm`**, **`Vertices X/Y/Z: 2`**.
2. `[01:58:15]`–`[01:59:13]` Über **`Shift + A`** (Suche) einen **`Mesh to SDF Grid`**-Node (`Band Width: 3`) und dahinter einen **`Grid to Mesh`**-Node (`Threshold: 0.000`, `Adaptivity: 0.000`) einfügen und verbinden: `Cube (Mesh)` → `Mesh to SDF Grid (Mesh)`, `Mesh to SDF Grid (SDF Grid)` → `Grid to Mesh (Grid)`, `Grid to Mesh (Mesh)` → `Group Output (Geometry)`.
   - *Wichtig zur `Voxel Size` (`[01:59:43]`–`[02:01:46]`):* Der Standardwert `30 cm` ist für ein `5 × 1 × 0.1 cm`-Objekt viel zu groß – das Mesh verschwindet im Viewport komplett. Erst beim Herunterstellen über `1 cm` → `0.5 cm` → `0.2 cm` auf **`0.05 cm`** (`Linksklick` auf `Voxel Size` → `0.05` → `Enter`) entsteht ein sauberer Voxel-Quader (bei `0.1 cm` Höhe genau 2 Voxel übereinander, ca. `5K` Vertices im Spreadsheet).

![SDF-Grundaufbau mit Cube, Mesh to SDF Grid und Grid to Mesh](screenshots/11_sdf_cube_mesh_to_sdf_grid.jpg)

3. `[02:02:40]`–`[02:05:13]` Per **`Shift + A`** eine **`UV Sphere`** (`Segments: 16`, `Rings: 8`, `Radius: 0.1 cm`), einen **`Transform Geometry`**-Node (`Translation X: 0 cm, Y: 0 cm, Z: 0.05 cm`), einen zweiten **`Mesh to SDF Grid`**-Node (`Band Width: 3`) sowie einen **`SDF Grid Boolean`**-Node (`Difference`) hinzufügen und wie folgt verdrahten:
   - `UV Sphere (Mesh)` → `Transform Geometry (Geometry)` → zweiter `Mesh to SDF Grid (Mesh)`.
   - Erster `Mesh to SDF Grid (SDF Grid)` (Cube) → **`Grid 1`** des `SDF Grid Boolean`.
   - Zweiter `Mesh to SDF Grid (SDF Grid)` (UV Sphere) → **`Grid 2`** des `SDF Grid Boolean`.
   - `SDF Grid Boolean (Grid)` → **`Grid`** von `Grid to Mesh`.
   - *Tipp (`[02:05:23]`–`[02:06:57]`):* In **beiden** `Mesh to SDF Grid`-Nodes dieselbe kleine **`Voxel Size`** eintragen (hier **`0.01 cm`**; Achtung: sehr rechenintensiv, `115K+` Vertices im Spreadsheet!).
   - *Sichtbares Ergebnis / Vorteil gegenüber Mesh-Boolean (`[02:07:39]`–`[02:09:10]`):* Auf der Oberseite entsteht eine saubere halbkugelförmige Mulde; es treten niemals überzählige Innen-Faces oder Self-Intersection-Fehler auf, weil `Grid to Mesh` erst ganz am Ende eine einzige geschlossene Außenhaut berechnet.

![SDF Grid Boolean (Difference) mit UV Sphere bei 0.01 cm Voxel Size](screenshots/12_sdf_grid_boolean_sphere.jpg)

4. `[02:09:26]`–`[02:10:23]` Zwischen `SDF Grid Boolean (Grid)` und `Grid to Mesh (Grid)` per **`Shift + A`** einen **`SDF Grid Fillet`**-Node einfügen (`SDF Grid Boolean → Grid` in `SDF Grid Fillet → Grid`, `SDF Grid Fillet → Grid` in `Grid to Mesh → Grid`) und **`Iterations`** auf **`8`** setzen, um die Übergänge/Kanten weicher abzurunden.
5. `[02:10:36]`–`[02:14:19]` Hinter `Grid to Mesh (Mesh)` für bessere Beurteilung im *Rendered Viewport* über **`Shift + A`** ein **`Set Material`** (`Material.001`) sowie zwei **`Set Shade Smooth`**-Nodes (`Face` und `Edge`, jeweils `Shade Smooth` aktiv) vor `Group Output` einfügen und bei Bedarf in **Properties → Modifiers** **`WeightedNormal`** + **`Subdivision Surface`** unter `GeometryNodes` ergänzen.
   - *Fazit zu SDF (`[02:14:38]`–`[02:16:46]`):* Für scharfkantige CAD-Teile derzeit noch zu rund/voxel-lastig und rechenhungrig, für organische Formen und fehlerfreie Booleans aber eine sehr spannende Alternative.

![SDF Grid Fillet und Shading-Nachbearbeitung im Node-Tree](screenshots/13_sdf_fillet_und_smoothing.jpg)

---

## 7. Curves: Bézier-Kurven, Cyclic, Extrude, Bevel & Profile (`[02:17:32]`)

Als dritte Modellierungstechnik stellt der Kurs **Curves** vor (`[02:17:32]`):

1. `[02:18:15]`–`[02:19:02]` Im *Layout*-Workspace (*3D Viewport → Object Mode*) über **`Shift + A → Curve → Bezier`** eine Bézier-Kurve (`BézierCurve`) erstellen.
2. `[02:19:21]`–`[02:21:54]` Mit **`Tab`** in den **Edit Mode** wechseln:
   - Jeder der beiden Standard-Kontrollpunkte besitzt zwei **Tangenten-Handles**; klicke einen Punkt oder ein Handle per **`Linksklick`** an und verforme die Kurve mit **`G`** + `Linksklick` (wie in Inkscape/Illustrator, `[02:19:50]`–`[02:20:15]`).
   - Klicke einen End-Kontrollpunkt per **`Linksklick`** an und drücke **`E`**, um weitere Kontrollpunkte samt Handles zu extrudieren (`[02:21:35]`).
3. `[02:22:00]`–`[02:22:22]` Mit **`N`** die rechte Sidebar im *3D Viewport* einblenden, auf den Tab **`Item`** klicken, das Panel **`Active Spline`** öffnen und die Checkbox **`Cyclic` (`U`)** aktivieren (Häkchen setzen), um Anfang und Ende zu einer geschlossenen Kontur zu verbinden.
4. `[02:22:55]`–`[02:23:55]` Curves sind nicht auf 2D beschränkt: Kontrollpunkte und Handles per `Linksklick` markieren und z. B. mit **`G` → `Z`** in die Höhe verschieben, um 3D-Steigungen zu erzeugen.

![Bézier-Kurve im Edit Mode mit Tangenten-Handles und aktivem Cyclic](screenshots/14_bezier_curve_edit_cyclic.jpg)

### Wichtige Einstellungen in den Object Data Properties (Grünes Kurven-Icon, `[02:24:05]`)

Wechsle rechts im **Properties**-Editor auf das **grüne Kurven-Icon (*Data*)** (alle Einstellungen wirken live):

- **`Shape → Resolution Preview U` & `Render U` (`[02:24:42]`–`[02:25:07]`):** Steuert die Kurven-Unterteilung im Viewport bzw. Rendering (`Preview U` Standard `12`, `Render U = 0` übernimmt den Preview-Wert; für glatte Renderings z. B. `96` eintragen).
- **`Shape → Twist Method` (`[02:25:08]`–`[02:26:12]`, `[02:34:15]`–`[02:35:10]`):** Verhindert unschöne Verdrehungen bei steilen 3D-Kurven (`Minimum` ist meist der beste Standard; **`Smooth`** glättet verbleibende Drehstellen).
- **`Geometry → Extrude` & `Offset` (`[02:26:34]`–`[02:28:25]`):** Unter `Geometry` den Wert **`Extrude`** (z. B. `0.1 cm` bis `0.5 cm`) erhöhen, um die Kurve zu einem senkrechten 3D-Band aufzuziehen; **`Offset`** verschiebt die Kontur nach innen (positiv) oder außen (negativ).

![Curve Geometry: Extrude (0.1 cm) erzeugt ein 3D-Band entlang der Kurve](screenshots/15_curve_geometry_extrude_offset.jpg)

- **`Geometry → Bevel` (`[02:28:57]`–`[02:33:05]`):**
  - **`Round`:** Erzeugt einen runden Querschnitt über **`Depth`** (Radius/Dicke) und **`Resolution`** (Segmentanzahl – niedrige Werte machen das Profil eckiger; ideal für Schläuche, Rohre oder Profile).
  - **`Object`:** Klicke in **`Object`** und wähle per Pipette oder Liste eine **zweite Curve** als Querschnittsprofil (`[02:30:20]`–`[02:30:36]`, Meshes werden hier nicht akzeptiert).
  - **`Profile`:** Öffnet darunter einen interaktiven Profil-Editor inkl. **`Preset`**-Dropdown (`[02:30:37]`–`[02:32:20]`), dessen Querschnitt sich auch direkt mit **`Extrude`** (im Screenshot z. B. `Extrude: 0.2 cm`, `Bevel → Profile`, `Depth: 0.1 cm`, `Resolution: 8`) zu einem geformten 3D-Rahmen kombinieren lässt (`[02:32:25]`–`[02:33:05]`).
- **`Shape → Fill Mode` (`[02:33:05]`–`[02:33:46]`):** Bestimmt über das Dropdown (`Full`, `Back`, `Front`, `None`), welche Seite bei gefüllten Kurven geschlossen wird.
- *Exkurs (`[02:37:50]`–`[02:39:28]`):* Klassisches **NURBS-Lofting** (Flächen zwischen mehreren Kurven aufspannen) unterstützt Blender von Haus aus leider nicht direkt – hierfür gibt es Extensions wie *Sverchok*.

![Curve Bevel im Profile-Modus kombiniert mit Extrude](screenshots/16_curve_bevel_custom_profile.jpg)

---

## 8. Offene Curves für Rohre/Kabel mit „Fill Caps“ (`[02:39:32]`)

Für Kabel, Leitungen oder offene Rohre an Modellen brauchst du eine **nicht-geschlossene** Bézier-Kurve (`[02:39:32]`):

1. `[02:39:40]`–`[02:41:20]` Im *Object Mode* über **`Shift + A → Curve → Bezier`** eine neue Kurve (`BézierCurve.001`) anlegen, mit **`Tab`** in den *Edit Mode* wechseln, per **`E`** und **`G` / `G → Z`** eine geschwungene Bahn verlegen und sicherstellen, dass im *N-Panel → Item → Active Spline* **`Cyclic` (`U`) deaktiviert** bleibt.
2. Rechts in **Properties → Object Data (grünes Kurven-Icon) → Geometry** den Wert **`Extrude`** auf **`0 cm`** (`Offset: 0 cm`) belassen, unter **`Bevel → Round`** die **`Depth`** auf **`0.1 cm`** und **`Resolution`** auf **`16`** einstellen.
3. `[02:41:54]`–`[02:42:20]` Direkt darunter unbedingt die Checkbox **`Fill Caps`** aktivieren!
   - *Sichtbares Ergebnis / Warum:* Ohne `Fill Caps` bleiben Anfang und Ende des Rohrs hohl/offen; mit aktivem `Fill Caps` verschließt Blender beide Endflächen sauber mit runden Deckeln (`[02:42:10]`–`[02:42:19]`).

![Offene Bézier-Kurve als Rohr/Kabel mit Bevel Depth und Fill Caps](screenshots/17_offene_curve_bevel_fill_caps.jpg)

> [!TIP]
> **Organisatorisches aus dem Kurs (`[02:42:53]`–`[02:43:42]`):** Termine, Beschreibungen, die beiden Abgaben mit den zugehörigen Märklin-Bauteilen sowie Hinweise zur Benotung werden im Laufe der Woche in **Ilias** eingetragen – alle Modelle sollen am Ende auch ein Material bekommen.

---

## 9. Sculpting-Grundlagen: Multiresolution-Modifier & Pinsel (`[02:44:00]`)

Als letzte der fünf Modellierungsarten zeigt der Kurs das **Sculpting** („digitales Töpfern“, ideal für organische Formen oder gezielte Oberflächen-Imperfektionen, `[02:44:22]`–`[02:46:16]`, `[03:00:38]`–`[03:01:03]`):

1. `[02:44:36]`–`[02:45:19]` Im *Object Mode* mit **`Shift + A → Mesh → Cube`** einen **`Cube`** (`2 cm`) anlegen (restliche Szene im *Outliner* ggf. über das Augen-Icon ausblenden) und oben in der Workspace-Leiste in den **Sculpting**-Workspace wechseln (schaltet automatisch in den **Sculpt Mode**).
2. `[02:47:18]`–`[02:49:13]` Da ein Würfel mit nur 8 Vertices zu grob zum Sculpten ist, rechts in **Properties → Modifiers** über **`Add Modifier → Generate → Multiresolution`** den **`Multires`**-Modifier hinzufügen und im Abschnitt **`Subdivision`** mehrfach auf den Button **`Subdivide`** klicken (`Sculpt` / `Render` zunächst auf **`2`**, für feine Details später bis **`5`**, `[03:01:39]`).
   - *Wichtig (`[02:51:52]`–`[02:52:09]`):* Wenn das Objekt beim Wechsel zurück in den *Object Mode* noch wie der Ausgangswürfel aussieht, im `Multires`-Modifier **`Levels Viewport`** von **`0`** ebenfalls hochsetzen (z. B. auf `2`), sonst zeigt der Object Mode nur das ununterteilte Basis-Mesh!

![Sculpting-Workspace mit Multiresolution-Modifier auf dem unterteilten Würfel](screenshots/18_sculpting_multiresolution_subdivide.jpg)

3. `[02:49:49]`–`[02:58:32]` Wichtige Sculpting-Werkzeuge & Einstellungen testen (Pinsel unten in der Brush-Leiste oder links in der Toolbar per **`Linksklick`** wählen, dann mit gedrückter **`Linker Maustaste`** über das Mesh streichen):
   - **Pinsel-Einstellungen oben im Header bzw. rechts unter *Properties → Tool → Brush Settings* (`[02:50:20]`–`[02:51:05]`):** **`Size`** (Pinselradius in `px`, z. B. `100 px` oder `50 px`, schnell per Taste **`F`** + Mausbewegung + `Linksklick`), **`Strength`** (Stärke, z. B. `0.500`, für deutliche Kerben bei `Crease Polish` auf **`5.000`**, schnell per **`Shift + F`**), **`Direction`** (**`+ Add`** / **`- Subtract`**, temporär umkehrbar mit **`Strg`** beim Malen) sowie der Slider **`Auto-Smooth`** für weichere Verformungen (bzw. **`Shift`** gedrückt halten zum Glätten).
   - **Typische Brushes:** **`Draw`** (Material auftragen), **`Clay Strips`**, **`Grab` / `Pull`** (Geometrie ziehen), **`Inflate`** (aufblasen/einfallen lassen, `[02:53:58]`), **`Crease Polish`** / **`Crease Sharp`** (weiche bzw. scharfe Rillen und Falten ziehen, `[02:54:55]`–`[02:57:10]`) sowie **`Box Mask`** (Rechteck mit `Linksklick-Drag` aufziehen, um Bereiche vorübergehend zu maskieren/schützen, `[02:58:00]`–`[02:58:32]`).

![Sculpting mit dem Crease-Polish-Pinsel und erhöhter Strength](screenshots/19_sculpting_brushes_crease_sharp.jpg)

---

## 10. Sculpting-Optimierung: Dyntopo, Remesh-Modifier & Abschlussüberblick (`[03:01:14]`)

Nach dem Anwenden (`Apply` im Modifier-Dropdown) eines 5-fach unterteilten `Multires`-Modifiers entsteht ein extrem dichtes Mesh über das gesamte Objekt hinweg (`[03:01:14]`–`[03:01:55]`). Um Geometrie zu sparen oder wieder eine saubere Topologie zu erhalten, gibt es zwei Wege:

1. **`Dyntopo` (Dynamic Topology, `[03:02:10]`–`[03:03:37]`):** Im *Sculpt Mode* oben rechts im Viewport-Header über die Checkbox **`Dyntopo`** aktivierbar (**wichtig:** muss *von Anfang an* auf einem Objekt **ohne** `Multires`-Modifier genutzt werden). Unterteilt das Mesh dynamisch **nur dort**, wo du tatsächlich mit dem Pinsel fährst – unveränderte Bereiche bleiben grob und speicherschonend.
2. **`Remesh` (Sculpt-Header vs. Remesh-Modifier, `[03:03:38]`–`[03:07:20]`):** Berechnet die Oberfläche per Voxel-Verfahren komplett neu mit gleichmäßiger Polygon-Verteilung.
   - *Hinweis (`[03:04:45]`–`[03:05:18]`):* Der **`Remesh`**-Button oben rechts im *Sculpt Mode*-Header funktioniert nicht direkt auf einem noch aktiven `Multires`-Modifier.
   - *Lösung über den Modifier-Stack:* Wechsle zurück in den **Object Mode** (z. B. *Layout*-Workspace), füge am `Cube` in **Properties → Modifiers** über **`Add Modifier → Generate → Remesh`** den **`Remesh`**-Modifier hinzu, wähle **`Voxel`**, stelle **`Voxel Size: 0.1 cm`** (`Adaptivity: 0 cm`) ein und aktiviere **`Smooth Shading`** (optional gefolgt von `Smooth by Angle 30°` oder einem `Subdivision Surface`-Modifier, `[03:06:55]`–`[03:07:19]`). Schalte im *3D Viewport* über das Overlays-Menü oben rechts **`Wireframe`** ein, um die gleichmäßige Voxel-Topologie (`1,658` Vertices) zu prüfen.

![Remesh-Modifier (Voxel, 0.1 cm) im Wireframe-Vergleich](screenshots/20_sculpting_remesh_modifier_wireframe.jpg)

### Abschlussüberblick: Alle 5 Modellierungsarten im Vergleich (`[03:08:05]`)

Zum Abschluss des Modeling-Blocks stehen alle fünf Techniken im *Layout*-Workspace im **Rendered Viewport** (`Z → Rendered`) nebeneinander (`[03:08:46]`–`[03:09:46]`): **Box Modeling**, **Geometry Nodes**, **SDF (Voxel-Nodes)**, **Bézier-Curves** und **Sculpting**. In der nächsten Einheit startet das Thema **Materials / Shader** – als erste Vorschau zeigt **Properties → Material (rotes Kugel-Icon)** für **`Material.001`** einen **`Principled BSDF`** mit grünem `Base Color`, **`Metallic = 1.000`** und **`Roughness = 0.339`**.

![Alle fünf Modellierungsansätze nebeneinander im Rendered Viewport](screenshots/21_alle_fuenf_modeling_methoden.jpg)

---

## 11. Shortcut- & Parameter-Cheat-Sheet

| Bereich / Werkzeug | Wichtige Einstellungen / Shortcuts |
| :--- | :--- |
| **Normal Selection + Delete Geometry** | `Direction` (`X = +1` / `-1`), `Threshold = 1°` → in `Delete Geometry` (`Face` / `All`, `Selection`) zum Entfernen innerer Kontakt-Faces |
| **Geometry Nodes Merge-Pipeline** | `Join Geometry` → `Realize Instances` (`Realize All`) → `Merge by Distance` (`0.01 cm`) → `Set Shade Smooth` (`Edge` & `Face`) |
| **WeightedNormal-Modifier** | `Weighting Mode = Face Area`, `Weight = 50`, `Threshold = 0.01` (**vor** `Smooth by Angle 30°` platzieren) |
| **SDF-Nodes (Blender 5.x)** | `Mesh to SDF Grid` (`Voxel Size = 0.01–0.05 cm`, `Band Width = 3`) → `SDF Grid Boolean` → `SDF Grid Fillet` → `Grid to Mesh` (`Threshold = 0.000`) |
| **Bézier-Curves (`Shift + A → Curve`)** | `Tab` (Edit Mode), `E` (Punkt extrudieren), `G → Z` (3D-Handles), `N → Active Spline → Cyclic (U)` |
| **Curve Properties (`Geometry`)** | `Extrude` (Band), `Offset`, `Bevel → Round / Object / Profile`, **`Fill Caps`** für geschlossene Rohrenden, `Twist Method = Minimum` |
| **Sculpting** | **`Multiresolution`**-Modifier (`Subdivide`, `Levels Viewport` prüfen!), `Auto-Smooth`, `Dyntopo` (lokale Unterteilung), **`Remesh`**-Modifier (`Voxel Size = 0.1 cm`) |

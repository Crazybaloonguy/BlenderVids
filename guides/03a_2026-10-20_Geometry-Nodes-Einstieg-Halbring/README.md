# Blender 5.2 – Teil 3a: Einstieg in Geometry Nodes & parametrischer Lochstreben-Grundkörper

- **Quelle:** `D:\BlenderVids\Video_2026-10-20_15-49-42.mp4`
- **Videodauer:** `01:28:08` (Vorlauf/Technikcheck bis `[00:10:48]`; kurze Maus-Akku-Unterbrechung `[00:56:59]`–`[00:57:46]`)
- **Erkannte Software-Version:** **Blender 5.2.0 LTS** (Fortsetzung von `uebung-001.blend`)
- **Ziel des Teils:** Den Übergang von manueller und Modifier-basierter Modellierung zu **vollständig parametrischem Modeling mit Geometry Nodes** vollziehen und einen Halbring mit variabler Auflösung, Radius, Höhe und Lochverhältnis sowie ein gespiegeltes/rotiertes Gegenstück für eine dynamische Lochstrebe aufbauen.

> [!NOTE]
> **Einordnung im Kurs:** Von `[00:00:00]` bis `[00:10:48]` läuft der Vorlauf mit Audio-/Menü-Check vor Kursbeginn; die eigentliche Vorlesung startet bei `[00:10:48]`. Nach einer kurzen Pause wegen leerer Maus-Akkus (`[00:56:59]`–`[00:57:46]`) endet Teil 3a bei `[01:25:53]` direkt vor der regulären Kurspause mit der Vorbereitung des `Holes`-Parameters (Fortsetzung in Teil 3b).

---

## Inhaltsverzeichnis

1. [Rückblick: Warum parametrisches Modeling mit Geometry Nodes? (`[00:10:48]`)](#1-rückblick-warum-parametrisches-modeling-mit-geometry-nodes-001048)
2. [Geometry-Nodes-Workspace einrichten & „Smooth by Angle“ verstehen (`[00:16:35]`)](#2-geometry-nodes-workspace-einrichten--smooth-by-angle-verstehen-001635)
3. [Erste Nodes: Cube, Socket-Farben & Mesh Bevel in Blender 5.2 (`[00:23:18]`)](#3-erste-nodes-cube-socket-farben--mesh-bevel-in-blender-52-002318)
4. [Basis-Zylinder anlegen & mit Cutter-Cube halbieren (`[00:32:25]`)](#4-basis-zylinder-anlegen--mit-cutter-cube-halbieren-003225)
5. [Group Inputs, Scene Units (m vs. cm) & „Viewer“-Node (`[00:43:00]`)](#5-group-inputs-scene-units-m-vs-cm--viewer-node-004300)
6. [Mesh Boolean reparieren („Manifold“) & Resolution-Parameter (`[00:58:40]`)](#6-mesh-boolean-reparieren-manifold--resolution-parameter-005840)
7. [Parametrisches Loch („Hole ratio (%)“) per Math-Nodes & 2. Boolean (`[01:03:45]`)](#7-parametrisches-loch-hole-ratio--per-math-nodes--2-boolean-010345)
8. [Zweite Ringhälfte via „Join Geometry“ & Vorbereitung für „Holes“ (`[01:14:35]`)](#8-zweite-ringhälfte-via-join-geometry--vorbereitung-für-holes-011435)
9. [Vollständiger Node-Tree (Referenz)](#9-vollständiger-node-tree-referenz)
10. [Shortcut- & Node-Cheat-Sheet](#10-shortcut---node-cheat-sheet)

---

## 1. Rückblick: Warum parametrisches Modeling mit Geometry Nodes? (`[00:10:48]`)

Zu Beginn fasst der Kurs die drei Loch-Methoden aus Teil 2 an der bestehenden Lochstrebe zusammen (`[00:11:25]`–`[00:12:37]`):

- **Methode 1 (Mitte):** Manuell aus einem Zylinder eingearbeitetes Loch – präzise, aber schwer nachträglich zu ändern, weil die Skalierung vom Pivot-Punkt abhängt (`[00:14:00]`–`[00:14:32]`).
- **Methode 2 (Bevel):** Parametrisch über den *Bevel*-Modifier gelöst (`[00:12:10]`).
- **Methode 3 (Boolean):** Nicht-destruktiv über einen abgezogenen Zylinder – Durchmesser und Position lassen sich jederzeit über das Cutter-Objekt anpassen (`[00:12:23]`–`[00:13:57]`).

![Rückblick auf die drei Loch-Methoden aus Teil 2](screenshots/01_rueckblick_drei_lochmethoden.jpg)

Um nicht nur einzelne Modifier zu kombinieren, sondern Bauteile **komplett prozedural** aus Parametern (Radius, Höhe, Auflösung, Lochzahl) zu erzeugen, folgt nun der nächste Schritt: **Geometry Nodes** (`[00:14:59]`–`[00:16:35]`).

---

## 2. Geometry-Nodes-Workspace einrichten & „Smooth by Angle“ verstehen (`[00:16:35]`)

1. `[00:16:38]` Im **3D Viewport** (*Object Mode*) ein beliebiges, speichersparendes Träger-Objekt anlegen: **`Shift + A → Mesh → Plane`** (4 Vertices / 4 Edges / 1 Face reichen völlig aus, da das Mesh im Tree gleich ersetzt wird).
2. `[00:16:56]` In der obersten Menüleiste (Workspace-Tabs) auf **`Geometry Nodes`** wechseln.
   - *Aufbau des Arbeitsbereichs:* Links oben liegt der **Spreadsheet Editor** (`Evaluated`, Domain `Mesh → Vertex` zeigt die 4 Vertex-Koordinaten der Plane), rechts oben der **3D Viewport** (*Object Mode*), unten der **Geometry Node Editor** (`[00:17:05]`–`[00:17:39]`).
   - *Tipp (`[00:17:41]`):* Die untere Timeline-Leiste bei Bedarf an der Oberkante nach unten wegziehen/schließen, um mehr Höhe für den Node-Tree zu gewinnen.
   - *Erwartetes Ergebnis:* Der Workspace ist dreigeteilt und zeigt die Plane im Viewport sowie ihre 4 Vertices im Spreadsheet.

![Geometry Nodes Workspace mit neuer Plane](screenshots/02_geometry_nodes_workspace_plane.jpg)

3. `[00:19:33]` Bei ausgewählter `Plane` im Header des **Geometry Node Editors** auf **`+ New`** klicken (alternativ rechts in **Properties → Modifiers → Add Modifier → Geometry Nodes**).
   - *Erwartetes Ergebnis:* Rechts im Modifier-Stack erscheint der Modifier **`GeometryNodes`** (blaues Nodes-Icon), und im Node-Editor liegen die beiden Start-Nodes **`Group Input`** und **`Group Output`** bereits über ihren grünen `Geometry`-Socket verbunden (`[00:19:44]`).
4. `[00:20:01]` *Wichtiges Grundverständnis:* Auch Blenders moderner **Smooth by Angle**-Modifier ist intern bereits eine Geometry-Nodes-Gruppe (`Group Input → Mesh` → `Set Shade Smooth` für *Edge/Face*, gesteuert über `Is Edge Smooth`, `Edge Angle (Unsigned Angle)`, `Less Than or Equal`, `And` und `Or` → `Group Output → Mesh`, `[00:21:03]`–`[00:21:15]`). Langfristig dient Geometry Nodes in Blender als Basis, um klassische Modifier anzupassen oder komplett selbst zu bauen (`[00:20:25]`–`[00:21:30]`).

![Smooth by Angle als eingebauter Geometry-Nodes-Aufbau](screenshots/03_smooth_by_angle_als_geonodes.jpg)

---

## 3. Erste Nodes: Cube, Socket-Farben & Mesh Bevel in Blender 5.2 (`[00:23:18]`)

Standardmäßig verbindet der neue Tree `Group Input → Geometry` direkt mit `Group Output → Geometry` – die ursprüngliche Plane wird also nur unverändert durchgeschleift (`[00:22:17]`–`[00:23:05]`).

1. `[00:23:21]` Im **Geometry Node Editor** **`Strg + Rechte Maustaste`** gedrückt halten und die rote Schnittlinie quer über die hellgrüne Verbindung zwischen **`Group Input → Geometry`** und **`Group Output → Geometry`** ziehen (*Cut Links*), da die Geometrie ab hier komplett prozedural neu erzeugt wird (`[00:23:33]`).
   - *Erwartetes Ergebnis:* Die Plane verschwindet im *3D Viewport* und im *Spreadsheet* (`Rows: 0`).
2. `[00:25:56]` Im **Geometry Node Editor** über **`Shift + A → Mesh → Primitives → Cube`** (oder Menü **`Add → Mesh → Primitives → Cube`**) einen **`Cube`**-Node einfügen und per Linksklick-Ziehen seinen hellgrünen Ausgang **`Cube → Mesh`** (rechts oben) mit dem hellgrünen Eingang **`Group Output → Geometry`** (links) verbinden (`[00:27:34]`).
   - *Socket-Farben und -Richtung richtig lesen (`[00:26:50]`–`[00:27:27]`):*
     - **Hellgrün** = *Geometry / Mesh* (`Cube → Mesh` → `Group Output → Geometry`).
     - **Lila (Violett)** = *Vector* (`Cube → Size`: `X = 100 cm`, `Y = 100 cm`, `Z = 100 cm`; Ausgang `UV Map`).
     - **Dunkelgrün** = *Integer* (Ganzzahlen, z. B. `Vertices X = 2`, `Vertices Y = 2`, `Vertices Z = 2`).
   - *Grundregel:* **Links** am Node liegen immer die **Eingänge** (*Inputs*), **rechts** die **Ausgänge** (*Outputs*, `[00:26:48]`).
   - *Erwartetes Ergebnis:* Im *3D Viewport* erscheint ein `100 cm × 100 cm × 100 cm`-Würfel mit `8 Vertices` im *Spreadsheet*.

![Cube Primitive und Socket-Farben im Geometry Node Editor](screenshots/04_cube_primitive_socket_farben.jpg)

3. `[00:29:15]` Über **`Shift + A → Search`** (oder `Space`) nach **`Mesh Bevel`** suchen (Neuerung in **Blender 5.2**) und den Node direkt auf die hellgrüne Leitung zwischen **`Cube → Mesh`** und **`Group Output → Geometry`** ziehen; sobald die Linie hell aufleuchtet, per Linksklick absetzen (`Cube → Mesh` → `Mesh Bevel → Mesh` → `Group Output → Geometry`, `[00:29:33]`–`[00:30:10]`).
   - *Sichtbare Standardwerte am `Mesh Bevel`:* Modus **`Edges`**, `Start/End Left/Right Offset = 10 cm`, `Segments = 1`, `Shape = 0.500`, `Selection` (lila Rauten-Socket).
   - *Erwartetes Ergebnis:* Alle Würfelkanten werden im *3D Viewport* prozedural um `10 cm` abgefast (`24 Vertices / 26 Faces`).

![Mesh Bevel Node Test am Cube in Blender 5.2](screenshots/05_mesh_bevel_node_test.jpg)

---

## 4. Basis-Zylinder anlegen & mit Cutter-Cube halbieren (`[00:32:25]`)

Für die abgerundeten Enden der Lochstrebe baut der Kurs zunächst einen parametrischen **Halbring** auf:

1. `[00:32:29]` Im **Geometry Node Editor** den **`Cube`**- und den **`Mesh Bevel`**-Node per Linksklick + `Shift + Linksklick` markieren und mit **`X`** (oder `Entf`) löschen. Danach über **`Shift + A → Mesh → Primitives → Cylinder`** einen **`Cylinder`**-Node einfügen und seinen hellgrünen Ausgang **`Cylinder → Mesh`** mit **`Group Output → Geometry`** verbinden (`[00:32:36]`).
2. `[00:32:52]` Startwerte per Linksklick direkt in den grauen/dunkelgrünen Eingabefeldern am **`Cylinder`**-Node setzen (`[00:33:07]`):
   - **`Vertices`** (dunkelgrün, *Integer*): **`32`**
   - **`Side Segments`**: **`1`** | **`Fill Segments`**: **`1`** (Standard belassen)
   - **`Radius`** (grau, *Float*): **`0.5 cm`** (Blender rechnet bei Eingabe mit Einheit `cm` in `0.005 m` um)
   - **`Depth`** (grau, *Float*): **`0.1 cm`**
3. `[00:34:58]` Das Dropdown **`Fill Type`** direkt im **`Cylinder`**-Node von *Triangles* auf **`N-Gon`** umstellen.
   - *Prüfung im 3D Viewport (`[00:35:32]`–`[00:35:42]`):* Oben rechts im *3D Viewport* auf den Pfeil neben **`Viewport Overlays`** (Doppelkreis-Icon) klicken → unter **Geometry** die Checkbox **`Wireframe`** (`1.000`) aktivieren.
   - *Warum N-Gon statt Triangles?* Statt 32 Tortenstück-Dreiecken entsteht oben und unten je eine saubere, flache N-Gon-Deckfläche, die sich bei Booleschen Schnitten ruhiger verhält; die rosa Rauten-Ausgänge (**`Top`**, **`Side`**, **`Bottom`**) liefern bei Bedarf direkte *Boolean Selections* für Materialien (`[00:35:57]`–`[00:36:18]`).

![Cylinder Node mit Fill Type N-Gon im Wireframe](screenshots/06_zylinder_fill_type_ngon.jpg)

4. `[00:38:38]` Da man im Geometry-Nodes-Tree nicht einfach in den *Edit Mode* wechseln und Punkte dauerhaft löschen kann (die Vertex-Indizes ändern sich bei jedem Parameterwechsel, `[00:37:04]`–`[00:37:38]`), wird der Zylinder mit einem **Cutter-Cube** halbiert:
   - **`Shift + A → Mesh → Primitives → Cube`** als zusätzlichen Node anlegen (nicht über *Node Swap* ersetzen, damit der `Cylinder` erhalten bleibt, `[00:38:13]`) und direkt am Node **`Size X: 1 cm`**, **`Y: 1 cm`**, **`Z: 0.2 cm`** (`Vertices X/Y/Z: 2`) setzen (`[00:38:56]`–`[00:40:45]`).
   - **`Shift + A → Geometry → Transform Geometry`** (oder über Search) auf die hellgrüne Ausgangsleitung von **`Cube → Mesh`** ziehen; sobald die Leitung hell aufleuchtet, loslassen (`Cube → Mesh` → `Transform Geometry → Geometry`, `[00:41:17]`–`[00:41:35]`). Modus auf **`Components`** belassen und **`Translation X: 0.5 cm`** (`Y: 0 cm`, `Z: 0 cm`, `Rotation: 0°`, `Scale: 1.000`) setzen (`[00:42:16]`).
   - **`Shift + A → Mesh → Operations → Mesh Boolean`** einfügen (Achtung: nicht *Boolean Math* oder *SDF Grid Boolean*, `[00:39:49]`–`[00:40:06]`), Operation auf **`Difference`** stellen (Solver steht zunächst noch auf **`Float`**) und **`Mesh Boolean → Mesh`** mit **`Group Output → Geometry`** verbinden.
   - *Fehlerbild im ersten Versuch (`[00:42:40]`):* Solange `Cylinder → Mesh` und `Transform Geometry → Geometry` versehentlich **beide** im länglichen Multi-Input-Socket **`Mesh 2`** stecken (und `Mesh 1` leer bleibt) oder der Standard-Solver **`Float`** aktiv ist, bleibt im Viewport nur ein fehlerhafter schmaler Flächenstreifen stehen (`[00:42:47]`).

![Erster Halbierungs-Versuch mit Transform Geometry und Mesh Boolean Float](screenshots/07_cutter_cube_transform_boolean_float.jpg)

---

## 5. Group Inputs, Scene Units (m vs. cm) & „Viewer“-Node (`[00:43:00]`)

Damit Radius, Cutter-Größe und Cutter-Verschiebung nicht von Hand nachgepflegt werden müssen, werden alle Maße über **Group Inputs** zentral gesteuert (`[00:43:10]`–`[00:43:43]`):

1. `[00:44:00]` Im **Geometry Node Editor** **`N`** drücken, um die rechte Sidebar zu öffnen, auf den vertikalen Tab **`Group`** klicken und unter **`Group Sockets`** auf **`+`** (→ *Input*) klicken (`[00:44:27]`–`[00:44:34]`):
   - **Name:** `Radius (cm)` (`[00:44:51]` / `[00:47:57]`)
   - **Type:** `Float` (grauer Socket), **Subtype:** `None`
   - **Default:** `0.500`, **Min:** `0.100`, **Max:** `2.000`, **Default Input:** `Default Value` (`[00:44:58]`–`[00:45:15]`)
   - *Wichtige Einheiten-Falle (`[00:46:14]`–`[00:47:25]`):* Verbindet man `Group Input → Radius (cm)` (`0.500`) direkt mit `Cylinder → Radius`, wird der Zylinder riesig (`50 cm` Radius!). Grund: Auch wenn die Szene auf Zentimeter eingestellt ist, arbeiten ungetypte Geometry-Nodes-Floats intern immer in **Metern / Scene Units** (`0.5` = `0.5 m` = `50 cm`).

![Group Sockets im Sidebar-Panel und das Unit-Problem](screenshots/08_group_sockets_radius_input.jpg)

2. `[00:48:14]` **Umrechnung cm → m für `Radius (cm)`:**
   - **`Shift + A → Utilities → Math → Math`** einfügen und das Operations-Dropdown auf **`Divide`** stellen (`Clamp` deaktiviert).
   - **Verbindung:** Grauer Ausgang **`Group Input → Radius (cm)`** → oberer grauer Eingang **`Divide → Value`**.
   - Unteren **`Value`**-Eingang fest auf **`100.000`** setzen.
   - Grauen Ausgang **`Divide → Value`** (`0.500 / 100 = 0.005`) → grauen Eingang **`Cylinder → Radius`** verbinden.
3. `[00:49:25]`–`[00:50:56]` **Zweiten Input `Height (cm)` anlegen:**
   - Unter **Group → Group Sockets → `+`** anlegen: **Name:** `Height (cm)`, **Type:** `Float`, **Subtype:** `None`, **Default:** `0.100`, **Min:** `0.050`, **Max:** `0.500`.
   - Den ersten **`Divide (100.000)`**-Node markieren, mit **`Shift + D`** duplizieren, **`Group Input → Height (cm)`** (grau) in den oberen Eingang **`Divide → Value`** stecken und seinen Ausgang **`Divide → Value`** (`0.001`) mit **`Cylinder → Depth`** verbinden.
   - *Erwartetes Ergebnis:* Rechts im Modifier-Panel erscheinen `Radius (cm) = 0.500` und `Height (cm) = 0.100`, der Zylinder behält exakt `0.5 cm` Radius und `0.1 cm` Höhe.

![Math Divide by 100 für saubere Zentimeter-Eingaben](screenshots/09_math_divide_100_zentimeter.jpg)

4. `[00:51:24]`–`[00:54:25]` **Cutter-Cube komplett parametrisieren:** Da **`Cube → Size`** ein **lila Vector-Socket** (`X, Y, Z`) ist, einen **`Combine XYZ`**-Node (**`Shift + A → Utilities → Vector → Combine XYZ`**) davor schalten:
   - **Math (`Multiply #1`) für Cutter-Breite & -Tiefe:** **`Shift + A → Utilities → Math`** (oder `Shift + D` auf `Divide`), Operation **`Multiply`**, unterer **`Value = 2.000`** (`Clamp` aus). Oberen Eingang **`Value`** mit dem Ausgang **`Divide (Radius) → Value`** (`0.005`) verbinden.
     - Den Ausgang **`Multiply #1 → Value`** (`0.010` = `1 cm`) sowohl in **`Combine XYZ → X`** als auch in **`Combine XYZ → Y`** stecken (`[00:53:18]`–`[00:53:33]`). *(Damit bleibt der Cutter ein Quadrat mit Seitenlänge `2 × Radius`, das die gesamte `+X`-Hälfte samt Seitenüberhang sauber abdeckt.)*
   - **Math (`Multiply #2`) für Cutter-Höhe:** **`Multiply #1`** mit **`Shift + D`** duplizieren (`Value = 2.000`), oberen Eingang **`Value`** mit dem Ausgang **`Divide (Height) → Value`** (`0.001`) verbinden und den Ausgang **`Multiply #2 → Value`** (`0.002` = `0.2 cm`) in **`Combine XYZ → Z`** führen, damit der Cutter oben und unten sicher übersteht (`[00:53:53]`–`[00:54:15]`).
   - Den lila Ausgang **`Combine XYZ → Vector`** mit dem lila Eingang **`Cube → Size`** verbinden.
5. `[00:54:45]`–`[00:55:26]` **Zwischenkontrolle mit dem „Viewer“-Node:** Zieht man eine grüne Leitung aus **`Cube → Mesh`** (oder nach **`Transform Geometry → Geometry`**) ins Leere und lässt los, erscheint ganz oben im Kontextmenü **`Viewer`** (grüner Eingang `Mesh` bzw. `Geometry`, weißes Monitor-Icon oben rechts aktiv).
   - *Erwartetes Ergebnis:* Der **3D Viewport** zeigt isoliert nur den Cutter-Cube (`1 cm × 1 cm × 0.2 cm`), und der **Spreadsheet Editor** schaltet oben links automatisch auf **`Viewer Node`** (`8 Vertices`), ohne dass `Group Output` umgesteckt werden muss (`[00:55:20]`–`[00:56:03]`). Danach den `Viewer`-Node mit **`X`** wieder entfernen.
6. `[00:56:25]`–`[00:58:25]` **Cutter-Verschiebung parametrisieren:** Den **`Combine XYZ`**-Node mit **`Shift + D`** duplizieren, den grauen Eingang **`X`** direkt mit dem **unmultiplizierten** Ausgang **`Divide (Radius) → Value`** (`0.005` = `0.5 cm`, nicht mit `Multiply`!) verbinden (`Y = 0.000`, `Z = 0.000` belassen) und den lila Ausgang **`Combine XYZ → Vector`** mit **`Transform Geometry → Translation`** verbinden.

![Combine XYZ für Cutter-Größe und Kontrolle mit dem Viewer-Node](screenshots/10_combine_xyz_und_viewer_node.jpg)

---

## 6. Mesh Boolean reparieren („Manifold“) & Resolution-Parameter (`[00:58:40]`)

1. `[00:59:16]`–`[00:59:32]` Im **`Mesh Boolean`**-Node (`Operation = Difference`) die beiden grünen Eingangsleitungen korrigieren:
   - **`Mesh 1`** (runder grüner Einzel-Socket oben = Basisgeometrie, die stehen bleibt): **`Cylinder → Mesh`** anschließen.
   - **`Mesh 2`** (länglicher grüner Multi-Socket unten = Abzugskörper): **`Transform Geometry → Geometry`** (der verschobene Cutter-Cube) anschließen.
   - Ausgang **`Mesh Boolean → Mesh`** → **`Group Output → Geometry`**.
2. `[00:59:37]`–`[01:00:07]` **Solver umstellen:** Im zweiten Dropdown des **`Mesh Boolean`**-Nodes den Solver von `Float` auf **`Manifold`** wechseln.
   - *Warum `Manifold` statt `Float` oder `Exact`?* `Float` ist zwar am schnellsten, scheitert aber oft an exakt bündigen Schnittflächen; `Exact` ist sehr robust, aber rechenintensiv; **`Manifold`** liefert bei geschlossenen Meshes sofort ein sauberes, schnelles Ergebnis (`[00:59:42]`–`[01:00:16]`).
   - *Erwartetes Ergebnis (`[01:00:36]`):* Im *3D Viewport* erscheint ein sauber halbierter Halbzylinder entlang der YZ-Ebene (`X = 0`), der sich über `Radius (cm)` und `Height (cm)` rechts im Modifier-Panel verzerrungsfrei skalieren lässt (`[01:00:47]`).

![Sauberer Halbzylinder über Mesh Boolean mit Solver Manifold](screenshots/11_mesh_boolean_manifold_halbring.jpg)

3. `[01:01:30]`–`[01:02:32]` **Resolution-Input hinzufügen:** In der rechten Sidebar (**`N` → Group → Group Sockets → `+`**) einen weiteren Input anlegen:
   - **Name:** `Resolution`
   - **Type:** `Integer` (dunkelgrüner Socket)
   - **Default:** `16`, **Min:** `8`, **Max:** `64`
   - Den dunkelgrünen Ausgang **`Group Input → Resolution`** mit dem dunkelgrünen Eingang **`Cylinder → Vertices`** verbinden.
   - *Praxis-Hinweis (`[01:02:13]`–`[01:02:29]`):* Neue Modifier-Felder übernehmen bei bereits aktiven Objekten den Default-Wert im UI oft nicht automatisch (starten auf `0`) – deshalb im **Modifier-Panel rechts** einmal manuell **`32`** eingeben und mit `Enter` bestätigen.

![Integer-Input Resolution im Modifier-Panel steuert die Zylinder-Vertices](screenshots/12_resolution_integer_input.jpg)

---

## 7. Parametrisches Loch („Hole ratio (%)“) per Math-Nodes & 2. Boolean (`[01:03:45]`)

Um den massiven Halbzylinder in einen **Halbring** zu verwandeln, wird ein zweiter, kleinerer Zylinder prozedural ausgestanzt (`[00:59:55]` / `[01:03:45]`):

1. `[01:03:56]` Den ersten **`Cylinder`**-Node markieren, mit **`Shift + D`** duplizieren (`Fill Type: N-Gon`, `Side Segments: 1`, `Fill Segments: 1` bleiben erhalten) und rechts unterhalb des ersten `Mesh Boolean` absetzen:
   - **`Vertices`** (dunkelgrün): mit **`Group Input → Resolution`** verbinden (`[01:04:10]`). *Warum?* Gleiche Segmentzahl innen wie außen sorgt für eine gleichmäßige, saubere Geometrie (`[01:12:00]`–`[01:12:37]`).
   - **`Depth`** (grau): mit dem Ausgang **`Multiply #2 → Value`** (`Height / 100 * 2`, also `0.002` m = `0.2 cm`) verbinden, damit der Loch-Zylinder oben und unten sauber übersteht (`[01:04:19]`–`[01:04:40]`).
2. `[01:05:32]`–`[01:08:28]` **Prozentualen Loch-Radius berechnen:** Statt einen festen Millimeterwert abzuziehen (der bei größerem Bauteilradius nicht mehr passt, `[01:05:59]`–`[01:06:17]`), wird in **Group → Group Sockets → `+`** ein Prozent-Input angelegt:
   - **Name:** `Hole ratio (%)`, **Type:** `Float` (grau), **Subtype:** `None`, **Default:** `20.000`, **Min:** `10.000`, **Max:** `50.000` (`[01:10:18]`–`[01:11:58]`). Im Modifier-Panel rechts zunächst auf **`25.000`** setzen.
   - **Math #1 (`Divide` – 1 % des Radius):** `Shift + A → Utilities → Math` (`Divide`), oberer **`Value`** ← **`Divide (Radius) → Value`** (`0.005`), unterer **`Value` = `100.000`** (`Clamp` aus) → ergibt `0.00005`.
   - **Math #2 (`Multiply` – Wandstärke in %):** `Shift + D`, Operation **`Multiply`**, oberer **`Value`** ← Ausgang **Math #1 (`Divide`) → `Value`**, unterer **`Value`** ← **`Group Input → Hole ratio (%)`** (`25.000`) → ergibt `0.00125`.
   - **Math #3 (`Subtract` – Innenradius berechnen):** `Shift + D`, Operation **`Subtract`**. **Auf die Reihenfolge achten:** oberer **`Value`** (Minuend) ← **`Divide (Radius) → Value`** (`0.005`), unterer **`Value`** (Subtrahend) ← Ausgang **Math #2 (`Multiply`) → `Value`** (`0.00125`).
   - Den grauen Ausgang **`Subtract → Value`** (`0.005 - 0.00125 = 0.00375`) in **`Cylinder (Loch) → Radius`** verbinden.

![Prozentuale Berechnung des inneren Loch-Radius mit Math-Nodes](screenshots/13_loch_radius_prozent_berechnung.jpg)

3. `[01:08:51]`–`[01:09:44]` Zweiten **`Mesh Boolean`**-Node (ersten `Mesh Boolean` mit `Shift + D` duplizieren oder via `Shift + A → Mesh → Operations → Mesh Boolean` auf die Ausgangsleitung ziehen) vor **`Group Output`** schalten (`Operation = Difference`, `Solver = Manifold`):
   - **`Mesh 1`** (oben, bleibt stehen): Ausgang **`Mesh Boolean #1 → Mesh`** (Halbzylinder).
   - **`Mesh 2`** (unten, wird abgezogen): Ausgang **`Cylinder (Loch) → Mesh`**.
   - Ausgang **`Mesh Boolean #2 → Mesh`** → **`Group Output → Geometry`**.
   - *Erwartetes Ergebnis im Viewport:* Ein sauberer, vollständig parametrischer **Halbring** (`68 Verts / 36 Faces` bei `Resolution = 32`) mit verstellbarem `Hole ratio (%)` (`25.000`, `[01:11:30]`–`[01:11:58]`).

![Zweites Mesh Boolean mit Hole ratio 25 Prozent](screenshots/14_zweites_boolean_hole_ratio.jpg)

4. `[01:13:01]`–`[01:13:47]` **Zwischenstand:** Mit nur **15 Nodes** entsteht so ein komplett parametrischer Halbring, der auf jede Änderung von `Hole ratio (%)`, `Resolution`, `Radius (cm)` und `Height (cm)` in Echtzeit reagiert.

![Übersicht des gesamten 15-Node-Trees für den parametrischen Halbring](screenshots/15_node_graph_uebersicht_15_nodes.jpg)

---

## 8. Zweite Ringhälfte via „Join Geometry“ & Vorbereitung für „Holes“ (`[01:14:35]`)

Um aus dem Halbring beide Endstücke der Lochstrebe zu erzeugen, werden zwei Pfade aus demselben Ausgang zusammengeführt (`[01:17:46]`–`[01:18:50]`):

1. `[01:17:54]`–`[01:18:45]` **`Join Geometry` & zweiten Pfad anlegen:**
   - **`Shift + A → Geometry → Join Geometry`** auf die hellgrüne Leitung zwischen **`Mesh Boolean #2 → Mesh`** und **`Group Output → Geometry`** einklinken (`Join Geometry → Geometry` ist ein länglicher grüner Multi-Input-Socket).
   - **`Shift + A → Geometry → Transform Geometry`** unterhalb dieser Leitung platzieren (`Mode = Components`).
   - Eine **zweite hellgrüne Leitung** aus **`Mesh Boolean #2 → Mesh`** in **`Transform Geometry → Geometry`** ziehen und den Ausgang **`Transform Geometry → Geometry`** ebenfalls in denselben Multi-Input-Socket **`Join Geometry → Geometry`** stecken.
   - *Unterschied zu Boolean (`[01:18:06]`–`[01:18:34]`):* `Join Geometry` verschmilzt keine Flächen und berechnet keine Schnitte, sondern bündelt zwei Geometrien einfach als gemeinsames Mesh-Objekt.
2. `[01:19:33]`–`[01:20:45]` **Warum Rotation statt negativer Skalierung?**
   - Setzt man in **`Transform Geometry`** `Scale X = -1.000` (bei `Translation X = 0.5 cm`), wird die Hälfte zwar gespiegelt, allerdings **invertieren sich auch die Flächen-Normalen** (im *3D Viewport* dunkel/fehlerhaft schattiert, `[01:19:45]`–`[01:20:20]`).

![Negative Skalierung auf X spiegelt zwar, invertiert aber die Normals](screenshots/16_join_geometry_spiegelung_normalen.jpg)

   - *Saubere Lösung (`[01:20:25]`–`[01:20:48]`):* **`Scale X/Y/Z`** auf **`1.000`** belassen, **`Translation`** zunächst auf `0 cm` setzen und stattdessen **`Rotation Z = 180°`** (`X = 0°`, `Y = 0°`) eintragen.
   - *Erwartetes Ergebnis:* Da der Ursprung exakt auf der Schnittkante (`X = 0`) liegt, schließt sich die zweite Ringhälfte sauber auf der Gegenseite zum geschlossenen Ring an – ohne invertierte Normalen.

![Saubere zweite Ringhälfte über Join Geometry und 180°-Rotation um Z](screenshots/17_join_geometry_rotation_180.jpg)

3. `[01:22:06]`–`[01:25:35]` **Vorbereitung für variable Lochanzahl (`Holes`):** Kurz vor der Pause legt der Kurs den Grundstein, um das rechte Endstück dynamisch nach außen zu schieben:
   - In **Group → Group Sockets → `+`** einen neuen Input anlegen (in der Liste ganz oben):
     - **Name:** `Holes`, **Type:** `Integer` (dunkelgrüner Socket), **Default:** `5`, **Min:** `3`, **Max:** `20` (`[01:22:16]`–`[01:22:31]`). Rechts im Modifier-Panel auf **`5`** setzen.
   - **Verschiebungs-Logik für `Transform Geometry → Translation` verdrahten:**
     - **Math (`Subtract`):** `Shift + A → Utilities → Math` (`Subtract`). Oberer **`Value`** ← **`Group Input → Holes`** (dunkelgrüner *Integer*-Socket konvertiert am grauen Eingang automatisch zu *Float*), unterer **`Value` = `1.000`** (`Clamp` aus) → ergibt `4`.
     - **Math (`Multiply`):** `Shift + A → Utilities → Math` (`Multiply`). Oberer **`Value`** ← Ausgang **`Subtract → Value`**, unterer **`Value`** ← **`Divide (Radius) → Value`** (`0.005` m = `0.5 cm`, aus dem ersten `Divide (100)`-Node) → ergibt `0.020` m (`2.0 cm`).
     - **`Combine XYZ`:** `Shift + A → Utilities → Vector → Combine XYZ`. Eingang **`X`** ← Ausgang **`Multiply → Value`**, **`Y = 0.000`**, **`Z = 0.000`** belassen.
     - Den lila Ausgang **`Combine XYZ → Vector`** mit dem lila Eingang **`Transform Geometry → Translation`** (dem `Rotation Z = 180°`-Node) verbinden (`[01:23:11]`–`[01:25:35]`).
   - *Erwartetes Ergebnis:* Das um `180°` rotierte rechte Endstück verschiebt sich um `(Holes - 1) × Radius` (`+2.0 cm` bei `Holes = 5`, `Radius = 0.5 cm`) entlang `+X` nach außen. Die Mittelstücke mit den Zwischenlöchern folgen nach der Pause in **Teil 3b**.

![Vorbereitung des Holes-Parameters mit Verschiebung entlang X](screenshots/18_holes_parameter_verschiebung_x.jpg)

---

## 9. Vollständiger Node-Tree (Referenz)

Die folgenden hochauflösenden Einzelansichten zeigen den kompletten Geometry-Nodes-Aufbau aus Teil 3a von links nach rechts zum direkten Nachbauen:

1. **Eingang, cm-Umrechnung (`Divide / 100.000`) & Grundkörper (`Cube` + `Cylinder`):**  
   `Group Input` liefert `Holes`, `Hole ratio (%)`, `Resolution`, `Radius (cm)` und `Height (cm)`. `Cylinder` nutzt `Fill Type: N-Gon`, `Side Segments: 1`, `Fill Segments: 1`; der Cutter-`Cube` (`Vertices X/Y/Z: 2`) erhält über `Multiply (2.000)` + `Combine XYZ` die Größe `(2r, 2r, 2h)` und wird per `Transform Geometry` (`Components`, `Translation X = r`, `Rotation = 0°`, `Scale = 1.000`) um den einfachen Radius verschoben.

![Vollständiger Node-Tree Teil 1: Group Input, Divide/100, Cylinder und Cube](screenshots/ref_gn_01_eingang_und_grundkoerper.png)

2. **Doppelter `Mesh Boolean` (`Difference`, Solver `Manifold`) & Lochverhältnis:**  
   `Mesh Boolean #1` schneidet den Cutter (`Mesh 2`) vom Außen-`Cylinder` (`Mesh 1`) ab; der zweite `Cylinder` zieht über `Mesh Boolean #2` (`Mesh 1` = Halbzylinder, `Mesh 2` = Loch-Zylinder) das innere Loch (`r - (r / 100 * Hole ratio (%))`, `Depth = 2h`) ab. Rechts davon startet die `Holes`-Verschiebung (`Holes - 1.000` → `Multiply` mit `r` → `Combine XYZ → X`).

![Vollständiger Node-Tree Teil 2: Mesh Booleans und Loch-Formel](screenshots/ref_gn_02_booleans_und_lochformel.png)

3. **Zweite Ringhälfte (`Rotation Z = 180°`) & `Join Geometry` → `Group Output`:**  
   Über `Transform Geometry` (`Components`, `Translation` aus `Combine XYZ`, `Rotation Z = 180°`, `Scale = 1.000`) und den Multi-Input-Socket von `Join Geometry → Geometry` entstehen beide Endstücke gemeinsam in `Group Output → Geometry` ohne invertierte Normalen.

![Vollständiger Node-Tree Teil 3: Transform Geometry Rotation Z 180° und Join Geometry](screenshots/ref_gn_03_rotation_und_join_output.png)

---

## 10. Shortcut- & Node-Cheat-Sheet

| Shortcut / Bedienung | Funktion im Geometry Node Editor |
| :--- | :--- |
| `Shift + A` | Node hinzufügen (*Add*-Menü / Suche) |
| `Strg + Rechte Maustaste` (ziehen) | Node-Verbindung durchschneiden (*Cut Links*) |
| `Shift + D` | Ausgewählte(n) Node(s) duplizieren |
| `X` / `Entf` | Ausgewählte(n) Node(s) löschen |
| `N` | Rechte Sidebar öffnen (**Group → Group Sockets** für Input-Parameter) |
| Node auf bestehende Linie ziehen | Klinkt den Node automatisch in die Verbindung ein (Linie leuchtet auf) |
| Grüne Leitung ins Leere ziehen → **`Viewer`** | Zeigt Zwischengeometrie isoliert im 3D Viewport & Spreadsheet (`Viewer Node`) an |

### Verwendete Geometry Nodes & Parameter (Überblick)

| Node / Group Socket | Wichtige Einstellungen & Aufgabe |
| :--- | :--- |
| **Group Input** | `Holes` (`Integer`, 3–20, Default `5`), `Hole ratio (%)` (`Float`, 10–50, Default `20` / im Panel `25.000`), `Resolution` (`Integer`, 8–64, Default `16` / im Panel `32`), `Radius (cm)` (`Float`, 0.1–2.0, Default `0.500`), `Height (cm)` (`Float`, 0.05–0.5, Default `0.100`) |
| **Math (`Divide / 100.000`)** | Rechnet Zentimeter-Eingaben in Blenders interne Meter-Einheiten um (`0.5 cm` → `0.005`) |
| **Cylinder (Außen & Loch)** | `Fill Type = N-Gon`, `Side/Fill Segments = 1`, `Vertices = Resolution`; Loch-Zylinder nutzt `Depth = Height/100 * 2` und `Radius = r - (r / 100 * Hole ratio (%))` |
| **Cube + Combine XYZ** | Cutter-Quader (`Size X = 2r`, `Y = 2r`, `Z = 2h`) + `Transform Geometry` (`Translation X = r`) für saubere Halbierung ohne koplanare Z-Kanten |
| **Mesh Boolean** | `Operation = Difference`, **`Solver = Manifold`** (`Mesh 1` = Basisgeometrie, `Mesh 2` = Abzugskörper) |
| **Transform Geometry** | `Components`, `Rotation Z = 180°` (statt `Scale X = -1.000`, um Normalen nicht zu invertieren) + `Translation X = (Holes - 1) * r` für die Strebenlänge |
| **Join Geometry** | Kombiniert beide Halbringe über seinen grünen Multi-Input-Socket `Geometry` zu einem gemeinsamen Output-Mesh |

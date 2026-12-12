# Blender 5.2 – Übung 03b: Geometry Nodes vervollständigen (Node Groups, Array, Mesh Bevel & Material)

- **Quelle:** `D:\BlenderVids\Video_2026-10-20_17-30-42.mp4`
- **Videodauer:** `01:26:23` (inkl. ca. 6 Minuten Technik-Check/Einstieg bis `[00:06:08]`)
- **Erkannte Software-Version:** **Blender 5.2.0 LTS** (Fortsetzung von `uebung-001.blend`, Workspace *Geometry Nodes*)
- **Ziel des Teils:** Die in Teil 3a begonnene prozedurale Lochstrebe in **Geometry Nodes** fertigstellen – mit symmetrischen Außenkappen, aufgeräumten **Node Groups** (`Outer Parts` und `Inner Part`), einem dynamischen **Array**-Mittelstück inklusive mathematischer Zentrierung, sauberer Netzverschmelzung (*Mesh Boolean Union* + *Merge by Distance*), winkelselektivem **Mesh Bevel** über *Edge Angle* sowie parametrischer Materialzuweisung (*Set Material*).

> [!NOTE]
> **Einordnung im Kurs:** Von `[00:00:00]` bis `[00:06:08]` gibt es einen kurzen organisatorischen Einstieg (Screenshot-Hinweis und Hinweis zum Bereich-Maximieren per `Ctrl + Space`). Ab `[00:06:08]` wird nahtlos der Geometry-Nodes-Baum aus Teil 3a weitergebaut. In der Zwischenpause gab es keinen langen Block – das Video läuft ab `[00:06:08]` durchgehend bis zum Abschluss bei `[01:26:15]`.

---

## Inhaltsverzeichnis

1. [Einstieg & zweite Außenkappe symmetrisch spiegeln (`[00:06:08]`)](#1-einstieg--zweite-außenkappe-symmetrisch-spiegeln-000608)
2. [Node Tree aufräumen: Node Groups (`Ctrl + G`) & Snapping (`[00:10:40]`)](#2-node-tree-aufräumen-node-groups-ctrl--g--snapping-001040)
3. [Mittelstück (`Inner Part`) modellieren & Division auslagern (`[00:14:02]`)](#3-mittelstück-inner-part-modellieren--division-auslagern-001402)
4. [Mittelstück vervielfachen (`Array`), Instanzen verstehen & zentrieren (`[00:30:10]`)](#4-mittelstück-vervielfachen-array-instanzen-verstehen--zentrieren-003010)
5. [Einzelteile verschmelzen: `Mesh Boolean (Union)` & `Merge by Distance` (`[00:43:52]`)](#5-einzelteile-verschmelzen-mesh-boolean-union--merge-by-distance-004352)
6. [Glätten mit `Smooth by Angle` & `Ignore Sharpness` (`[00:52:27]`)](#6-glätten-mit-smooth-by-angle--ignore-sharpness-005227)
7. [Kanten abrunden mit `Mesh Bevel` & `Edge Angle`-Selektion (`[00:54:04]`)](#7-kanten-abrunden-mit-mesh-bevel--edge-angle-selektion-005404)
8. [Material im Node Tree steuern (`Set Material` & `Group Input`) (`[01:11:48]`)](#8-material-im-node-tree-steuern-set-material--group-input-011148)
9. [Shading-Analyse, parametrisches Fazit & Ausblick (`[01:18:36]`)](#9-shading-analyse-parametrisches-fazit--ausblick-011836)
10. [Vollständiger Node-Tree (Referenz)](#10-vollständiger-node-tree-referenz)
11. [Shortcut- & Parameter-Cheat-Sheet](#11-shortcut---parameter-cheat-sheet)

---

## 1. Einstieg & zweite Außenkappe symmetrisch spiegeln (`[00:06:08]`)

Zu Beginn (`[00:06:08]`) zeigt der Workspace **Geometry Nodes** (Objekt `Plane`, Modifier `GeometryNodes`) den Stand aus Teil 3a: Im **Properties → Modifiers**-Panel rechts sind die fünf Gruppen-Parameter **`Holes`** (`5`), **`Hole ratio (%)`** (`25.000`), **`Resolution`** (`32`), **`Radius (cm)`** (`0.500`) und **`Height (cm)`** (`0.100`) angelegt. Der erste `Mesh Boolean` (`Difference`, `Manifold`) speist bereits einen `Transform Geometry`-Node (`Rotation Z = 180°`, `Translation` über einen `Combine XYZ`-Node am `Multiply`-Ausgang), der eine erste Außenkappe über `Join Geometry` ausgibt (`[00:07:31]`).

![Ausgangsstand aus Teil 3a](screenshots/01_einstieg_stand_teil3a.jpg)

Damit auch das gegenüberliegende Balkenende exakt im gleichen Abstand zum Ursprung sitzt (im **Geometry-Nodes-Editor**, Hauptebene `Plane > GeometryNodes > Geometry Nodes`):

1. `[00:08:06]` **Transform Geometry duplizieren & anschließen:** Den bestehenden **`Transform Geometry`**-Node per `Linksklick` markieren, mit **`Shift + D`** duplizieren und oberhalb des Originals ablegen. Dann **`Mesh Boolean → Mesh`** zusätzlich in **`Transform Geometry (Kopie) → Geometry`** ziehen und dessen Ausgang **`Geometry`** als zweiten Strang in den grünen Multi-Input **`Join Geometry → Geometry`** führen.
2. `[00:08:17]` **Rotation zurücksetzen:** Im duplizierten **`Transform Geometry`**-Node unter **`Rotation`** das Feld **`Z`** von `180°` auf **`0°`** ändern (`X = 0°`, `Y = 0°`, `Z = 0°`), da die Ausgangs-Endkappe bereits in die andere Richtung zeigt.
3. `[00:08:32]`–`[00:10:06]` **X-Verschiebung per Float-Negation spiegeln:** Über **`Shift + A`** einen **`Math`**-Node (`Utilities → Math → Math`, Operation: **`Multiply`**, `Clamp` deaktiviert, unterer `Value = -1.000`) sowie einen **`Combine XYZ`**-Node (`Utilities → Vector → Combine XYZ`) oberhalb der bestehenden Kette anlegen und wie folgt verdrahten:
   - Ausgang **`Value`** des bestehenden **`Multiply`**-Nodes (der bereits in `X` des unteren `Combine XYZ` geht) **zusätzlich** in den oberen **`Value`**-Eingang des neuen **`Multiply (-1.000)`**-Nodes führen.
   - **`Multiply (-1.000) → Value`** in **`Combine XYZ (neu) → X`** führen (`Y = 0.000` und `Z = 0.000` belassen).
   - **`Combine XYZ (neu) → Vector`** in **`Transform Geometry (oben) → Translation`** verbinden.
   - *Wichtig (`[00:09:02]`–`[00:09:33]`):* Nicht den fertigen `Vector`-Ausgang des unteren `Combine XYZ` multiplizieren, sondern gezielt nur den einzelnen Float-Wert **vor** dem neuen `Combine XYZ` mit `-1.000` invertieren.
   - *Erwartetes Ergebnis:* Im **3D Viewport** stehen beide halbrunden Außenkappen spiegelsymmetrisch auf `-X` und `+X` und wandern bei jeder Änderung von `Holes` im Modifier-Panel gleichmäßig nach links und rechts (`[00:10:21]`).

![Beide Außenkappen symmetrisch verschoben](screenshots/02_aussenkappen_symmetrisch.jpg)

---

## 2. Node Tree aufräumen: Node Groups (`Ctrl + G`) & Snapping (`[00:10:40]`)

Bevor das Mittelstück hinzukommt, werden alle Nodes der beiden Endstücke im **Geometry-Nodes-Editor** zu einer wiederverwendbaren **Node Group** gebündelt (`[00:10:50]`):

1. `[00:11:22]` **Node Group erstellen:** Mit **`B`** (Box Select) bzw. gedrückter `Linksklick`-Auswahl alle Nodes zwischen `Group Input` und `Group Output` (also alle Endkappen-Nodes inklusive `Join Geometry`, **ohne** den äußeren `Group Input` und `Group Output`) markieren und **`Ctrl + G`** (oder `Rechtsklick → Make Group`) drücken.
   - *Ergebnis:* Blender öffnet die neue Gruppe (`Plane > GeometryNodes > NodeGroup`) und erzeugt automatisch einen inneren **`Group Input`** (mit den benötigten Sockets `Resolution`, `Radius (cm)`, `Height (cm)`, `Hole ratio (%)`, `Holes`) sowie einen **`Group Output`** (`Geometry`) (`[00:11:36]`–`[00:12:49]`).
2. `[00:11:53]` **Ebenen wechseln:** Mit **`Tab`** (oder Klick auf `GeometryNodes` in der Breadcrumb-Leiste oben links im Geometry-Nodes-Editor: `Plane > GeometryNodes > NodeGroup`) auf die Hauptebene zurückspringen; ein ausgewähltes Gruppen-Node lässt sich per **`Tab`** jederzeit wieder öffnen.

![Node Group erstellt mit Group Input und Hierarchie-Pfad](screenshots/03_node_group_erstellen.jpg)

3. `[00:12:58]`–`[00:13:34]` **Umbenennen & Einklappen:** Auf der Hauptebene den neuen Gruppen-Node per `Linksklick` auswählen, mit **`F2`** (oder `Rechtsklick → Rename`) in **`Outer Parts`** umbenennen und bei Bedarf mit einem Klick auf den kleinen Pfeil **`>`** links im Node-Titel einklappen.
4. `[00:13:39]` **Node-Snapping aktivieren:** Im Header des **Geometry-Nodes-Editors** oben rechts auf das kleine **Magnet-Icon** (*Snap*) klicken – Nodes rasten beim Verschieben mit `G` nun sauber am Raster ein.

![Umbenannte Node Group Outer Parts](screenshots/04_outer_part_eingeklappt.jpg)

---

## 3. Mittelstück (`Inner Part`) modellieren & Division auslagern (`[00:14:02]`)

Für jedes mittlere Segment zwischen zwei Löchern dient ein Quader (`Cube`) als Basis, aus dem links und rechts zwei Halbkreise per *Boolean* herausgeschnitten werden (`[00:14:47]`):

### Zentimeter-Umrechnung auslagern (`Ctrl + X` Dissolve) (`[00:15:43]`)

1. `[00:15:46]`–`[00:16:46]` **Divide-Nodes auf die Hauptebene holen:** `Outer Parts` auswählen, mit **`Tab`** öffnen und die beiden **`Divide`**-Nodes (`Operation: Divide`, `Clamp` aus, unterer `Value = 100.000`, direkt hinter `Group Input` für `Radius (cm)` und `Height (cm)`) mit `Linksklick` + `Shift + Linksklick` markieren. Mit **`Ctrl + C`** kopieren, per **`Tab`** auf die Hauptebene zurückkehren, direkt hinter dem äußeren **`Group Input`** per **`Ctrl + V`** einfügen und neu verdrahten:
   - **`Group Input → Radius (cm)`** in oberen **`Divide (100.000) → Value`** (oberer Eingang) → dessen Ausgang **`Value`** in **`Outer Parts → Radius (cm)`**.
   - **`Group Input → Height (cm)`** in unteren **`Divide (100.000) → Value`** (oberer Eingang) → dessen Ausgang **`Value`** in **`Outer Parts → Height (cm)`**. *(Hinweis: Die Eingänge von `Outer Parts` behalten ihre Beschriftung `Radius (cm)` / `Height (cm)`, erhalten ab jetzt aber Meter-Werte.)*
2. `[00:16:57]`–`[00:17:34]` **Doppelte Division in `Outer Parts` auflösen:** Zurück in **`Outer Parts`** (`Tab`), beide dort verbliebenen **`Divide (100.000)`**-Nodes markieren und mit **`Ctrl + X`** (*Dissolve*) entfernen; anschließend per **`Tab`** wieder auf die Hauptebene wechseln.
   - *Warum `Ctrl + X` statt `X`?* Normales Löschen (`X`) trennt alle Leitungen, während **Dissolve (`Ctrl + X`)** den Node herausnimmt und Eingang sowie Ausgang direkt verbunden lässt – die Geometrie kehrt sofort in den korrekten Maßstab zurück.

![Divide-Nodes ausgelagert und per Ctrl+X entfernt](screenshots/05_divide_ausgelagert_dissolve.jpg)

### Cube-Basis & überstehende Schnittzylinder (`[00:18:42]`)

Auf der Hauptebene unterhalb von `Outer Parts` werden zunächst der Basisquader und ein überstehender Schnittzylinder aufgebaut (zum Live-Prüfen vorübergehend mit in ein `Join Geometry` vor `Group Output` stecken):

1. `[00:18:47]`–`[00:19:51]` **Cube anlegen & skalieren:** Über **`Shift + A`** einen **`Cube`** (*Mesh → Primitives → Cube*, `Vertices X/Y/Z = 2`), einen **`Combine XYZ`** und einen **`Math`**-Node (`Operation: Multiply`, `Clamp` aus, unterer `Value = 2.000`) anlegen:
   - Oberen **`Divide (100.000) → Value`** (umgerechneter `Radius`) in den oberen **`Value`**-Eingang von **`Multiply (2.000)`** verbinden.
   - **`Multiply (2.000) → Value`** sowohl in **`Combine XYZ → X`** als auch in **`Combine XYZ → Y`** verbinden (`2 × Radius` = Strebenbreite/Lochabstand).
   - Unteren **`Divide (100.000) → Value`** (umgerechnete `Height`) direkt in **`Combine XYZ → Z`** verbinden.
   - **`Combine XYZ → Vector`** in **`Cube → Size`** verbinden.
2. `[00:20:22]`–`[00:22:14]` **Schnittzylinder & Loch-Radius aufbauen:** Über **`Shift + A`** einen **`Cylinder`** (*Mesh → Primitives → Cylinder*) mit **`Fill Type = N-Gon`**, `Side Segments = 1`, `Fill Segments = 1` anlegen und anschließen:
   - **`Group Input → Resolution`** in **`Cylinder → Vertices`**.
   - Loch-Radius-Kette über drei **`Math`**-Nodes aufbauen (`Divide` → `Multiply` → `Subtract`):
     1. **`Math (Divide)`** (`Value 2 = 100.000`): **`Group Input → Hole ratio (%)`** in den oberen `Value`-Eingang (`Hole ratio / 100`).
     2. **`Math (Multiply)`**: **`Divide → Value`** in oberen `Value`, umgerechneten **`Radius`** (vom oberen `Divide 100.000`) in unteren `Value`.
     3. **`Math (Subtract)`**: umgerechneten **`Radius`** in oberen `Value`, **`Multiply → Value`** in unteren `Value` (`Radius - Radius × Hole ratio / 100`).
     4. **`Subtract → Value`** in **`Cylinder → Radius`** verbinden.
3. `[00:22:54]`–`[00:23:45]` **Zylinderhöhe (`Depth`) verdoppeln:** Einen weiteren **`Math`**-Node (`Operation: Multiply`, `Clamp` aus, unterer `Value = 2.000`) anlegen, umgerechnete **`Height`** (vom unteren `Divide 100.000`) in den oberen `Value`-Eingang stecken und **`Multiply → Value`** in **`Cylinder → Depth`** führen (`2 × Height`).
   - *Wichtige Boolean-Regel (`[00:23:09]`):* Schnittkörper dürfen bei Boolean-Operationen niemals exakt bündig auf den Ober-/Unterflächen abschließen (*Coplanar Faces*), da der Solver sonst Fehler erzeugt – durch die doppelte Höhe ragt der Zylinder oben und unten sauber heraus.

![Cube-Mittelstück und überstehender Schnittzylinder](screenshots/06_inner_cube_und_zylinder.jpg)

### Beide Schnittzylinder positionieren & `Mesh Boolean` (`[00:23:56]`)

1. `[00:24:01]`–`[00:26:15]` **Zylinder auf `+Radius` und `-Radius` verschieben:** Zwei **`Transform Geometry`**-Nodes (`Shift + A → Geometry → Operations → Transform Geometry`) und einen **`Join Geometry`**-Node anlegen, **`Cylinder → Mesh`** in **beide** `Transform Geometry → Geometry`-Eingänge führen und deren Verschiebung getrennt aufbauen (`Rotation = 0°`, `Scale = 1.000`):
   - **Oberer `Transform Geometry` (`+Radius`):** **`Combine XYZ`** anlegen, umgerechneten **`Radius`** in **`X`** (`Y = 0.000`, `Z = 0.000`) → **`Vector`** in **`Translation`**.
   - **Unterer `Transform Geometry` (`-Radius`):** **`Math (Multiply, Value 2 = -1.000)`** mit umgerechnetem **`Radius`** im oberen `Value` → in **`Combine XYZ → X`** (`Y = 0.000`, `Z = 0.000`) → **`Vector`** in **`Translation`**.
   - Beide **`Transform Geometry → Geometry`**-Ausgänge in den Multi-Input **`Join Geometry → Geometry`** führen.
2. `[00:26:30]`–`[00:28:31]` **Halbkreise per `Mesh Boolean` herausschneiden:** Einen **`Mesh Boolean`**-Node (`Shift + A → Mesh → Operations → Mesh Boolean`) einfügen:
   - **Operation:** **`Difference`**, **Solver:** **`Manifold`**
   - **`Cube → Mesh`** in **`Mesh 1`** (Basisquader bleibt stehen)
   - **`Join Geometry → Geometry`** (beide verschobenen Schnittzylinder) in **`Mesh 2`** (werden abgezogen)
   - *Stolperfalle (`[00:27:20]`–`[00:28:24]`):* Falls das Mittelstück im Viewport noch wie ein ungeschnittener Quader aussieht, prüfen, ob noch eine alte direkte Test-Verbindung von `Cube → Mesh` in das nachfolgende `Join Geometry` vor `Group Output` führt; diese Verbindung mit `Strg + Rechtsklick` (Cut Links) oder Auswahl + `X` entfernen, sodass nur **`Mesh Boolean → Mesh`** weitergeführt wird.

![Mittelstück mit Mesh Boolean Difference Manifold](screenshots/07_inner_part_boolean_manifold.jpg)

3. `[00:29:34]`–`[00:30:07]` **Mittelstück als `Inner Part` gruppieren:** Alle Nodes des Mittelstücks (vom `Multiply (2.000)` und der `Hole ratio`-Kette bis einschließlich `Mesh Boolean`, **ohne** die beiden äußeren `Divide (100.000)`-Nodes, `Outer Parts` und das finale `Join Geometry`) mit `B` markieren, **`Ctrl + G`** drücken, per **`Tab`** auf die Hauptebene zurückkehren und den neuen Gruppen-Node per `F2` in **`Inner Part`** umbenennen.
   - *Erwartetes Ergebnis:* Auf der Hauptebene liegen nun `Outer Parts` (`Geometry`-Ausgang) und `Inner Part` (`Mesh`-Ausgang) sauber nebeneinander. In `Inner Part` übernimmt `Group Input` die vier Anschlüsse in der Reihenfolge `Value` (Radius in m), `Hole ratio (%)`, `Value` (Height in m) und `Resolution`.

![Beide Node Groups Outer Parts und Inner Part](screenshots/08_outer_und_inner_groups.jpg)

---

## 4. Mittelstück vervielfachen (`Array`), Instanzen verstehen & zentrieren (`[00:30:10]`)

### `Duplicate Elements` vs. `Array`-Node (`[00:30:41]`)

Während ein Test mit **Duplicate Elements** (`Face`, `[00:30:41]`–`[00:31:20]`) alle Kopien zunächst einfach übereinanderstapelt, bietet der in Blender 5.2 integrierte **Array**-Node direkte Positionierungs-Modi (`[00:31:39]`):

1. `[00:32:03]`–`[00:32:58]` **Array einfügen & `Count = Holes - 1` verdrahten:** Im **Geometry-Nodes-Editor** über **`Shift + A`** einen **`Array`**-Node (Suche: `Array`) anlegen, **`Inner Part → Mesh`** in **`Array → Geometry`** verbinden und den Modus im Dropdown auf **`Line`** belassen. Da die beiden `Outer Parts`-Endkappen bereits zwei Löcher abschließen, braucht die Mitte `Holes - 1` Elemente (`3` Löcher → `2` Stück, `5` Löcher → `4` Stück):
   - Einen **`Math`**-Node (`Operation: Subtract`, `Clamp` aus, unterer `Value = 1.000`) vor dem `Array` anlegen.
   - **`Group Input → Holes`** in den oberen `Value`-Eingang des `Subtract`-Nodes führen und **`Subtract → Value`** in **`Array → Count`** stecken.
2. `[00:33:23]`–`[00:34:49]` **Offset-Modus `Relative` einstellen:** Im `Array`-Node den Tab **`Relative`** aktiv lassen und unter `Offset` **`X = 1.000`**, `Y = 0.000`, `Z = 0.000` einstellen (`Rotation = 0°`, `Scale = 1.000`, Checkbox **`Realize Instances` deaktiviert**):
   - **`Relative`** *(hier gewählt)*: `Offset X = 1.000` verschiebt jede Kopie exakt um `1×` die Objektbreite entlang `+X`.
   - **`Offset`:** Fester Abstand in cm/m unabhängig von der Objektgröße.
   - **`Endpoint`:** Verteilt alle Kopien gleichmäßig zwischen Start- und Endpunkt.

![Array-Node mit Count und Offset-Modi](screenshots/09_array_node_parameter.jpg)

### Exkurs: Was sind Instanzen? (`[00:34:44]`–`[00:36:25]`)

- Normale Duplikate legen für jede Kopie eigene Vertices und Faces im Arbeitsspeicher an (RAM-intensiv).
- **Instanzen** speichern das Ausgangs-Mesh nur **einmal** im RAM und merken sich für jede Kopie lediglich Position, Rotation und Skalierung. Viele Nodes können Instanzen erst ganz am Ende über **`Realize Instances`** wieder in echtes, bearbeitbares Mesh umwandeln (`[00:36:08]`).

### Das Array exakt zwischen den Endkappen zentrieren (`[00:36:37]`)

Da das `Array` standardmäßig vom Ursprung aus nach `+X` wächst, muss es per **`Transform Geometry`** nach `-X` zurückverschoben werden (`[00:33:19]`–`[00:41:12]`):

1. Hinter den `Array`-Node einen **`Transform Geometry`**-Node setzen (**`Array → Geometry`** in **`Transform Geometry → Geometry`**; `Rotation = 0°`, `Scale = 1.000`) und diesen vorerst mit in `Join Geometry` führen.
2. Davor die Zentrierungs-Formel aus drei **`Math`**-Nodes und einem **`Combine XYZ`**-Node exakt wie folgt verdrahten:
   - **`Math (Multiply)`:** Ausgang **`Value`** des **`Subtract (1.000)`**-Nodes (`Holes - 1`) in den oberen `Value`-Eingang; umgerechneten **`Radius`** (Ausgang des oberen `Divide 100.000`) in den unteren `Value`-Eingang (`(Holes - 1) × Radius`).
   - **`Math (Subtract)`:** Ausgang **`Multiply → Value`** in den oberen `Value`-Eingang; umgerechneten **`Radius`** (vom oberen `Divide 100.000`) in den unteren `Value`-Eingang (`(Holes - 1) × Radius - Radius`, gleicht aus, dass das erste Element bereits bei `0` zentriert liegt).
   - **`Math (Multiply)`:** Ausgang **`Subtract → Value`** in den oberen `Value`-Eingang; unteres Feld auf **`-1.000`** setzen (invertiert nach `-X`).
   - **`Combine XYZ`:** **`Multiply (-1.000) → Value`** in **`X`** (`Y = 0.000`, `Z = 0.000`) → **`Combine XYZ → Vector`** in **`Transform Geometry → Translation`** verbinden.
3. `[00:41:13]`–`[00:42:28]` **Parametertest:** Im **Properties → Modifiers**-Panel nacheinander `Holes` auf `3`, `5` und `13` stellen sowie `Hole ratio (%)`, `Resolution`, `Radius (cm)` und `Height (cm)` variieren.
   - *Erwartetes Ergebnis:* Alle Innen- und Außenteile schließen bei jedem Parameterwert lückenlos bündig aneinander an.

![Zentriertes Array über Math-Nodes und Parameter-Steuerung](screenshots/10_array_zentriert_mathe.jpg)

---

## 5. Einzelteile verschmelzen: `Mesh Boolean (Union)` & `Merge by Distance` (`[00:43:52]`)

Obwohl die Balkenteile optisch aneinanderliegen, zeigt Blender im **3D Viewport** an den Stoßstellen noch orangene Trennkanten – es sind noch getrennte Teilkörper (`[00:44:33]`):

1. `[00:45:03]`–`[00:45:56]` **Mit `Mesh Boolean (Union)` verschmelzen:** Den bisherigen `Join Geometry`-Node vor `Group Output` mit `X` löschen und stattdessen einen **`Mesh Boolean`**-Node (`Shift + A → Mesh → Operations → Mesh Boolean`) einfügen:
   - **Operation:** **`Union`**, **Solver:** **`Manifold`**
   - Sowohl **`Outer Parts → Geometry`** als auch **`Transform Geometry → Geometry`** (das zentrierte Array) in den Multi-Input **`Mesh`** des `Mesh Boolean`-Nodes ziehen und **`Mesh Boolean → Mesh`** in **`Group Output → Geometry`** verbinden.
   - *Ergebnis:* Alle Teilkörper verschmelzen zu einem einzigen zusammenhängenden Mesh ohne innere Trennwände (`[00:45:45]`).
2. `[00:46:05]`–`[00:46:55]` **Nahtpunkte mit `Merge by Distance` verschweißen:** Hinter `Mesh Boolean` einen **`Merge by Distance`**-Node (`Shift + A → Mesh → Operations → Merge by Distance`) in die Leitung hängen (**`Mesh Boolean → Mesh`** in **`Merge by Distance → Geometry`**):
   - Modus-Dropdown auf **`All`** belassen (`Selection` unverbunden) und **`Distance` von `0.1 cm` auf `0.01 cm`** senken, damit nur exakt übereinanderliegende Nahtpunkte verschweißt werden.

![Mesh Boolean Union und Merge by Distance](screenshots/11_union_und_merge_by_distance.jpg)

3. `[00:49:27]`–`[00:49:44]` **Kontrolle im Spreadsheet-Editor (oben links):** Unter *Evaluated → Mesh* auf **`Vertex`**, **`Edge`** bzw. **`Face`** klicken und `Merge by Distance` kurz mit **`M`** (*Mute*) stummschalten und erneut **`M`** drücken: Bei `Holes = 5` sinkt die Geometriezahl von **408 Vertices / 632 Edges / 216 Faces** auf saubere **400 Vertices / 620 Edges / 212 Faces** – überflüssige Nahtpunkte an den Übergängen sind also zuverlässig bereinigt.
4. `[00:49:52]`–`[00:51:00]` **Absicherung mit `Realize Instances`:** Zwischen **`Merge by Distance → Geometry`** und **`Group Output → Geometry`** einen **`Realize Instances`**-Node (`Shift + A → Instances → Realize Instances`, Checkbox **`Realize All` aktiviert**, `Depth = 0`) einfügen, falls an anderer Stelle im Baum noch Instanzen übrig wären (hier realisiert bereits `Mesh Boolean Union`).

![Vertex-Reduktion im Spreadsheet prüfen](screenshots/12_merge_vertex_count_pruefen.jpg)

---

## 6. Glätten mit `Smooth by Angle` & `Ignore Sharpness` (`[00:52:27]`)

Im **Properties → Modifiers**-Panel rechts (Objekt `Plane` markiert) unterhalb des `GeometryNodes`-Modifiers über **`Add Modifier → Normals → Smooth by Angle`** den Glättungs-Modifier (`Angle = 30°`) hinzufügen. Zunächst bleiben die Lochwände trotzdem facettiert (`[00:52:29]`–`[00:52:38]`):

- **Lösung (`[00:52:39]`–`[00:53:20]`):** Im Modifier **`Smooth by Angle`** direkt unter `Angle: 30°` die Checkbox **`Ignore Sharpness`** per `Linksklick` aktivieren.
- *Erwartetes Ergebnis:* Alle gerundeten Innen- und Außenflächen mit Flächenwinkeln unterhalb von `30°` werden sofort weich schattiert, während die `90°`-Kanten oben und unten scharf bleiben.
- *Hinweis (`[00:53:28]`–`[00:53:55]`):* Ein zusätzlicher *Subdivide Mesh*-Node lohnt sich bei diesem Setup nicht, da sich die Rundungsqualität bereits verlustfrei über den eigenen **`Resolution`**-Parameter im `GeometryNodes`-Modifier steuern lässt.

![Smooth by Angle mit Ignore Sharpness aktiviert](screenshots/13_smooth_by_angle_ignore_sharpness.jpg)

---

## 7. Kanten abrunden mit `Mesh Bevel` & `Edge Angle`-Selektion (`[00:54:04]`)

Um realistische Lichtreflexe an den scharfen `90°`-Kanten zu erhalten, wird im **Geometry-Nodes-Editor** zwischen **`Realize Instances → Geometry`** und **`Group Output → Geometry`** ein **`Mesh Bevel`**-Node (`Shift + A → Mesh → Operations → Mesh Bevel`) ergänzt (`[00:54:04]`):

1. `[00:54:18]`–`[00:55:25]` **Basis-Werte setzen:** Im `Mesh Bevel`-Node das Dropdown auf **`Edges`** belassen, die vier Offset-Felder (**`Start Left Offset`**, **`Start Right Offset`**, **`End Left Offset`**, **`End Right Offset`**) von `10 cm` auf **`0.025 cm`** (`0.25 mm`) heruntersetzen, **`Miter`** aus lassen und **`Segments = 1`** sowie **`Shape = 0.500`** einstellen.

### Problem: Vertikale Rundungs-Kanten werden mitgebevelt (`[00:55:30]`)

Im **3D Viewport** im *Wireframe*-Modus (bzw. bei testweise niedrigem `Resolution = 8`, `[00:58:28]`–`[00:59:20]`) zeigt sich, dass **Mesh Bevel** ohne `Selection` **alle** Kanten bearbeitet – auch die vertikalen Kanten entlang der runden Lochwände, was dort die Geometrie zerreißt.

![Wireframe zeigt unerwünschtes Beveln an runden Kanten](screenshots/14_mesh_bevel_wireframe_problem.jpg)

### Lösung: Nur Kanten über `30°` per `Edge Angle` selektieren (`[01:00:00]`)

1. `[01:02:33]`–`[01:05:15]` **Winkel-Selektion vor `Mesh Bevel → Selection` aufbauen:** Drei Nodes über `Shift + A` anlegen und wie folgt verdrahten:
   - **`Edge Angle`** (`Mesh → Read → Edge Angle`) und **`Compare`** (`Utilities → Math → Compare`, Datentyp auf **`Float`**, Operation auf **`Greater Than`**): **`Edge Angle → Unsigned Angle`** in **`Compare → A`** verbinden. *(Unterschied zu `Signed Angle`: `Unsigned` liefert immer positive Winkel ohne Unterscheidung zwischen konkav und konvex, `[01:06:10]`.)*
   - **`Integer`** (`Input → Constant → Integer`, Wert auf **`30`** setzen) und **`Math`** (`Operation: To Radians`): **`Integer → Integer`** in **`To Radians → Value`** verbinden und **`To Radians → Value`** in **`Compare → B`** stecken – weil Blenders Winkelfunktionen intern im Bogenmaß (*Radians*) rechnen (`[01:03:14]`–`[01:04:43]`).
   - **`Compare → Result`** in **`Mesh Bevel → Selection`** verbinden.
2. `[01:08:00]`–`[01:09:10]` *Warum funktioniert `30°`?* Bei `32` Segmenten beträgt der Winkel zwischen zwei benachbarten Loch-Faces nur ca. `11.25°` (`360° / 32`). Alles unter `30°` bleibt unberührt, während ausschließlich die `90°`-Ober- und Unterkanten sauber gefast werden.
3. `[01:09:43]`–`[01:10:16]` **Feinschliff:** Im **GeometryNodes**-Modifier **`Resolution`** auf **`64`** erhöhen und in **`Mesh Bevel`** alle vier Offsets (`Start/End Left/Right Offset`) auf **`0.015 cm`** (`0.15 mm`) verkleinern (`Segments = 1`, `Shape = 0.500`).
   - *Erwartetes Ergebnis:* Die Ober- und Unterkanten erhalten eine schmale, gleichmäßige Fase ohne Artefakte an den Lochwänden.

![Edge Angle und Compare Selection für Mesh Bevel](screenshots/15_edge_angle_compare_selection.jpg)

![Feinerer Bevel mit 0.15 mm und Resolution 64](screenshots/16_bevel_verfeinert_015mm.jpg)

---

## 8. Material im Node Tree steuern (`Set Material` & `Group Input`) (`[01:11:48]`)

Nach dem Anlegen einer Boden-Plane und eines Test-Materials für das Rendering (`[01:11:55]`–`[01:13:15]`) fällt auf: Ein Material, das klassisch im **Properties → Material**-Tab dem Ausgangsobjekt (`Plane`) zugewiesen wird, erscheint **nicht** auf der prozedural im Geometry-Nodes-Baum neu erzeugten Geometrie (`[01:13:18]`–`[01:14:04]`).

1. `[01:14:34]`–`[01:14:55]` **Set Material einfügen:** Im **Geometry-Nodes-Editor** zwischen **`Mesh Bevel → Mesh`** und **`Group Output → Geometry`** einen **`Set Material`**-Node (`Shift + A → Material → Set Material`) einhängen (`Selection` bleibt unverbunden) und im Material-Dropdown testweise das gewünschte Material (z. B. `Material`) auswählen.
2. `[01:17:53]`–`[01:18:25]` **Über `Group Input` parametrisieren:** Den **`Material`**-Eingangs-Socket des **`Set Material`**-Nodes per `Linksklick`-Ziehen mit dem freien runden Ausgangs-Socket am **`Group Input`** (ganz links im Baum, unter `Geometry` bzw. ganz unten) verbinden. Blender legt daraufhin automatisch den neuen Gruppen-Eingang **`Material`** direkt unter `Geometry` an.
   - *Erwartetes Ergebnis:* Rechts im **Properties → Modifiers**-Panel des `GeometryNodes`-Modifiers erscheint ab sofort das Feld **`Material`** – jedes Balken-Duplikat (z. B. `Plane` und `Plane.001`) lässt sich direkt im Modifier mit einem eigenen Material (z. B. `Material` bzw. `Material.001`) versehen.

![Set Material mit Group Input verknüpft](screenshots/17_set_material_group_input.jpg)

---

## 9. Shading-Analyse, parametrisches Fazit & Ausblick (`[01:18:36]`)

- **Shading-Streifen auf der Oberseite (`[01:18:58]`–`[01:23:55]`):** Auf den großen ebenen NGon-Flächen können durch das Zusammenspiel von *Mesh Bevel* (`Segments` / `Shape`) und *Smooth by Angle* (`Ignore Sharpness`) leichte Schattierungsstreifen entstehen. Ein Test mit einem *Triangulate*-Node behebt dies hier nicht (`[01:20:27]`–`[01:20:56]`); ausschlaggebend sind die Winkel- und Bevel-Übergänge (`[01:21:00]`–`[01:23:55]`).
- **Fazit zum parametrischen Workflow (`[01:24:00]`–`[01:25:40]`):** Die komplette Lochstrebe lässt sich nun per Objekt-Duplikat beliebig oft wiederverwenden (z. B. als 5er- oder 8er-Balken), bleibt in **`Holes`**, **`Hole ratio (%)`**, **`Resolution`**, **`Radius (cm)`**, **`Height (cm)`** sowie **`Material`** jederzeit anpassbar und ließe sich über Rechtsklick → *Insert Keyframe (`I`)* sogar animieren (`[01:24:26]`).
- **Ausblick (`[01:25:43]`):** Nächste Woche werden weitere Geometry-Nodes-Ansätze vorgestellt, mit denen sich ähnliche Bauteile noch anders aufbauen lassen.

![Fertiger parametrischer Balken und Duplikate im Rendered View](screenshots/18_ergebnis_duplikate_balken.jpg)

---

## 10. Vollständiger Node-Tree (Referenz)

Die drei hochauflösenden Detail-Screenshots dokumentieren das fertige `Inner Part`-Setup und die `Array`-Zentrierung aus Teil 3b:

1. **`Inner Part` – Eingang & Dimensionierung (`Cube` + `Cylinder`):**  
   `Group Input` übergibt die bereits in Meter umgerechneten Werte (`Value` = Radius in m, `Hole ratio (%)`, `Value` = Height in m, `Resolution`): `Multiply (2.000) → Combine XYZ (X/Y)` + `Height → Combine XYZ (Z)` speist `Cube → Size` (`Vertices X/Y/Z = 2`); `Divide (100.000) → Multiply (Radius) → Subtract (Radius - Produkt)` speist `Cylinder → Radius`, `Multiply (Height × 2.000)` speist `Cylinder → Depth` und `Resolution` geht in `Cylinder → Vertices` (`Fill Type: N-Gon`, `Side/Fill Segments: 1`).

![Inner Part Node Group Eingang: Cube, Cylinder und Loch-Berechnung](screenshots/ref_gn_04_inner_part_eingang_und_formel.png)

2. **`Inner Part` – Doppelte Endkappen-Subtraktion & `Mesh Boolean` (`Difference`, `Manifold`):**  
   `Cylinder → Mesh` läuft in zwei `Transform Geometry`-Nodes (`Combine XYZ → Translation`: einmal `+Radius` in `X`, einmal `Multiply (-1.000)` → `Combine XYZ → X` für `-Radius`), die per `Join Geometry` gebündelt und in `Mesh Boolean (Difference, Manifold)` als `Mesh 2` von `Cube → Mesh` (`Mesh 1`) abgezogen werden; `Mesh Boolean → Mesh` geht in `Group Output → Mesh`.

![Inner Part Node Group Ausgang: Transform Geometry, Join Geometry und Mesh Boolean](screenshots/ref_gn_05_inner_part_boolean_output.png)

3. **Haupt-Baum – `Array`-Node (`Count = Holes - 1`) & Zentrierungs-Formel:**  
   `Subtract (Holes - 1.000) → Value` geht in `Array → Count` (`Line`, `Relative`, `Offset X: 1.000`, `Realize Instances` deaktiviert); die Kette `Multiply ((Holes - 1) × Radius)` → `Subtract (- Radius)` → `Multiply (-1.000)` → `Combine XYZ (X)` → `Transform Geometry → Translation` zentriert das Array exakt zwischen beiden `Outer Parts`-Endkappen.

![Array-Node mit Relative Offset X 1.000 und Zentrierungs-Formel](screenshots/ref_gn_06_array_und_zentrierung.png)

---

## 11. Shortcut- & Parameter-Cheat-Sheet

| Shortcut / Node / UI | Funktion |
| :--- | :--- |
| `Ctrl + G` | Markierte Nodes zu einer **Node Group** zusammenfassen |
| `Tab` (oder Breadcrumb-Leiste) | In eine ausgewählte **Node Group** hinein- bzw. wieder herauswechseln |
| `Ctrl + X` (*Dissolve*) | Node löschen, **ohne** die bestehenden Ein-/Ausgangsverbindungen zu kappen |
| `M` | Ausgewählten Node stumm schalten (*Mute*) |
| **Magnet-Icon** (Node Editor Header) | Raster-Snapping für sauberes Ausrichten der Nodes aktivieren |
| `I` / Rechtsklick auf Modifier-Feld | Parameter als Keyframe animierbar machen (*Insert Keyframe*) |

### Verwendete Geometry Nodes & Modifier-Einstellungen (Überblick)

| Baustein | Wichtige Einstellungen & Zweck |
| :--- | :--- |
| **Outer Parts** (Node Group) | Endkappen auf `+X` und `-X` (über `Combine XYZ` + `Multiply -1.000` und `Z = 0° / 180°`) |
| **Inner Part** (Node Group) | `Cube` (`X/Y = 2×Radius`, `Z = Height`) minus `2× Cylinder` (`Depth = 2×Height`) via `Mesh Boolean` (`Difference`, `Manifold`) |
| **Array** + Zentrierung | `Line`, `Count = Holes - 1`, `Relative Offset X = 1.000`; zentriert via `-((Holes - 1) × Radius - Radius)` |
| **Mesh Boolean (Union)** | `Operation = Union`, `Solver = Manifold` – verschmilzt `Outer Parts` und `Array` zu einem Mesh |
| **Merge by Distance** | `Selection = All`, `Distance = 0.01 cm` – verschweißt doppelte Naht-Vertices (`408 → 400`) |
| **Mesh Bevel** + **Edge Angle** | `Offsets = 0.015 cm`, `Shape = 0.500`; `Selection` = `Edge Angle (Unsigned) > To Radians(30°)` |
| **Set Material** | Verknüpft mit `Group Input` für freie Materialwahl im Geometry-Nodes-Modifier |
| **Smooth by Angle** (Modifier) | `Angle = 30°`, **`Ignore Sharpness` aktiv** (damit Geometry-Nodes-Flächen glatt schattiert werden) |

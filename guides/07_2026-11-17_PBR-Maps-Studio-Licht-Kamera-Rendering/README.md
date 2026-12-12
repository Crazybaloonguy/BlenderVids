# Blender 5.3 – Teil 7: PBR-Bildtexturen, 3-Punkt-Licht, Hohlkehle, HDRIs, Kamera & EEVEE vs. Cycles

- **Quelle:** `D:\BlenderVids\Video_2026-11-17_15-50-26.mp4`
- **Videodauer:** `02:55:51` (inkl. Intro-Orga `[00:06:25]`–`[00:09:57]` und ca. 21,5 Minuten Pause von `[01:23:32]` bis `[01:45:03]`)
- **Erkannte Software-Version:** **Blender 5.3.0** (Fortsetzung von `uebung-001.blend`)
- **Ziel des Teils:** Die Materials-Sektion um externe **PBR-Bildtexturen** (*Diffuse, Roughness, Normal, Displacement, ARM*) von Poly Haven erweitern, anschließend eine komplette **Studio-Beleuchtung** (3-Punkt-Licht, Hohlkehle, Hintergrundlichter, HDRIs mit *Shadow Catcher*, subtiler Volumen-Nebel) aufbauen, die **Kamera** samt *Depth of Field* einrichten und schließlich ein finales Rendering mit **EEVEE vs. Cycles** ausgeben.

> [!NOTE]
> **Einordnung im Kurs:** Bis `[00:09:57]` werden Fragen zu verpassten Übungsterminen (Hinweis in der Abgabe vermerken) und der anstehenden Projekt-Abgabe besprochen. Ab `[00:09:57]` folgen PBR-Bildtexturen und ab `[01:05:45]` Licht-Setups. Von `[01:23:32]` bis `[01:45:03]` ist Pause. Nach der Pause entstehen Hohlkehle, Kamera, HDRI-Integration, Volumen-Nebel und die Render-Einstellungen für die Abgabe auf ILIAS (`[02:54:07]`–`[02:55:44]` mit Hinweis auf die Blockwoche in der Folgewoche).

---

## Inhaltsverzeichnis

1. [PBR-Bildtexturen von Poly Haven laden & einrichten (`[00:09:57]`)](#1-pbr-bildtexturen-von-poly-haven-laden--einrichten-000957)
2. [Normal Maps (OpenGL vs. DirectX) & echtes Displacement (`[00:22:20]`)](#2-normal-maps-opengl-vs-directx--echtes-displacement-002220)
3. [ARM-Maps, Moos in Fugen (AO) & nasse Steine über Coat/Curves (`[00:32:55]`)](#3-arm-maps-moos-in-fugen-ao--nasse-steine-über-coatcurves-003255)
4. [Lichtarten & klassisches 3-Punkt-Licht-Setup (`[01:05:45]`)](#4-lichtarten--klassisches-3-punkt-licht-setup-010545)
5. [Nach der Pause: Hohlkehle, Fresnel-Boden & Hintergrundlichter (`[01:45:03]`)](#5-nach-der-pause-hohlkehle-fresnel-boden--hintergrundlichter-014503)
6. [Kamera anlegen & mit „Camera to View“ ausrichten (`[01:57:27]`)](#6-kamera-anlegen--mit-camera-to-view-ausrichten-015727)
7. [HDRIs von Poly Haven, World-Shader & „Shadow Catcher“ (`[02:01:40]`)](#7-hdris-von-poly-haven-world-shader--shadow-catcher-020140)
8. [Volumen-Nebel im Studio verfeinern (`[02:18:37]`)](#8-volumen-nebel-im-studio-verfeinern-021837)
9. [Kamera-Einstellungen: Brennweite, Shift & Depth of Field (`[02:23:05]`)](#9-kamera-einstellungen-brennweite-shift--depth-of-field-022305)
10. [Render Engines im Vergleich: EEVEE vs. Cycles & Bild-Export (`[02:31:35]`)](#10-render-engines-im-vergleich-eevee-vs-cycles--bild-export-023135)
11. [Shortcut- & Parameter-Cheat-Sheet](#11-shortcut---parameter-cheat-sheet)

---

## 1. PBR-Bildtexturen von Poly Haven laden & einrichten (`[00:09:57]`)

Um fotorealistische Oberflächen wie Naturstein nicht komplett prozedural nachbauen zu müssen, bindet der Kurs externe PBR-Texturen (*Physically Based Rendering*) auf einer neuen `10 cm`-Plane ein (`[00:10:06]`–`[00:10:39]`):

![Blender 5.3.0 und neue 10-cm-Plane](screenshots/01_blender_version_und_plane.jpg)

1. `[00:10:06]` **Test-Plane anlegen (*3D Viewport → Object Mode*):** Mit `Shift + A → Mesh → Plane` eine neue Ebene erzeugen, links unten im Panel *Adjust Last Operation* die **Size** auf `10 cm` stellen und die `Plane` per `G → Y` (etwas nach vorne) sowie `G → Z` leicht über den Boden heben.
   - *Erwartetes Ergebnis:* Eine `10 cm`-große Testfläche (`Plane` im *Outliner*) schwebt frei über dem restlichen Setup.
2. `[00:11:38]` **PBR-Paket herunterladen (*Browser → polyhaven.com/textures*):** Auf **polyhaven.com** (*CC0-Lizenz*, frei auch für Hochschulprojekte nutzbar) unter *Textures → Stone* das Material **`slate_driveway`** öffnen, rechts beim Download-Dropdown **`2K`** sowie **`ZIP`** mit **`EXR`** (ohne `.blend`/`.gltf`) wählen (`[00:14:00]`–`[00:14:27]`) und die ZIP-Datei in einen Unterordner deines Projektordners entpacken.
3. `[00:16:34]` **Material anlegen & Diffuse-Map laden (*Workspace: Shading → Shader Editor [Object]*):** Im *Outliner* die neue **`Plane`** per `Linksklick` auswählen und im *Shader Editor*-Header auf **`+ New`** klicken (`Principled BSDF` und `Material Output` erscheinen). Per `Shift + A → Texture → Image Texture` einen Bild-Node platzieren (`[00:16:57]`), darin auf **`Open`** klicken, **`slate_driveway_diff_2k.exr`** (*Diffuse* = Farbinformation) laden und den Ausgang **`Color`** (gelb) in **`Base Color`** (gelb) des `Principled BSDF` ziehen (`[00:17:21]`–`[00:17:44]`).
   - *Erwartetes Ergebnis:* Auf der Plane erscheint die graue Schiefer-Farbtextur, wirkt ohne Rauheits- und Normaldaten aber noch gleichmäßig flach.
4. `[00:18:01]` **Koordinaten-Steuerung vorschalten (*Shader Editor [Object]*):** Per `Shift + A → Input → Texture Coordinate` und `Shift + A → Vector → Mapping` (`Type: Point`) links vor die *Image Texture* setzen. **`Generated`** (violett) von *Texture Coordinate* in **`Vector`** (violett) von *Mapping* stecken und **`Vector`** von *Mapping* in **`Vector`** der `diff`-`Image Texture` führen.
   - *Warum Texture Coordinate + Mapping?* Über diesen einen *Mapping*-Node steuerst du später *Scale*, *Location* und *Rotation* für alle verknüpften Bild-Maps gleichzeitig, ohne dass einzelne Kanäle auseinanderlaufen (`[00:18:25]`–`[00:18:56]`).
5. `[00:19:16]` **Roughness-Map & Kontrast-Anpassung einbinden (*Shader Editor [Object]*):** Den `diff`-Node per `Linksklick` markieren, mit `Shift + D` duplizieren, darunter absetzen, über das **Ordner-Icon** **`slate_driveway_rough_2k.exr`** laden und **`Mapping → Vector`** in **`Vector`** dieser neuen *Image Texture* ziehen. Per `Shift + A → Color → Brightness/Contrast` einen Kontrast-Node dazwischensetzen: **`Color`** (gelb) von `slate_driveway_rough_2k.exr` → **`Color`** (*Brightness/Contrast*, z. B. **`Brightness: -0.800`**, **`Contrast: 5.300`**) → **`Color`** in **`Roughness`** (grau) des `Principled BSDF` (`[00:20:33]`–`[00:21:16]`).
   - *Erwartetes Ergebnis:* Da die rohe Roughness-Map sehr kontrastarm ist, sorgt *Brightness/Contrast* für deutlich sichtbare Unterschiede zwischen matten Fugen und glänzenderen Schieferplatten.
6. `[00:21:52]` **Color Space umstellen (*Shader Editor → `slate_driveway_rough_2k.exr`-Node*):** **Wichtig:** Im Dropdown **`Color Space`** (standardmäßig `Linear Rec.709` / `sRGB`) bei **allen** Maps außer der reinen Farb-Map (*Diffuse*) auf **`Non-Color`** umstellen!
   - *Warum `Non-Color`?* Daten-Maps (Roughness, Normal, Displacement, ARM) enthalten physikalische Werte statt Farben – eine Farbkurven-Umrechnung würde Glanz und Tiefe verfälschen (`[00:22:09]`–`[00:22:19]`).

![Shader-Setup mit Diffuse und Roughness](screenshots/02_pbr_diffuse_roughness_nodes.jpg)

---

## 2. Normal Maps (OpenGL vs. DirectX) & echtes Displacement (`[00:22:20]`)

### Normal Map einbinden (`[00:22:20]`)

1. `[00:22:34]` **OpenGL-Normal-Map laden (*Shader Editor [Object]*):** Eine bestehende *Image Texture* per `Linksklick` + `Shift + D` duplizieren, über das **Ordner-Icon** **`slate_driveway_nor_gl_2k.exr`** (**OpenGL**, nicht `..._nor_dx` für DirectX) laden, **`Mapping → Vector`** in **`Vector`** verbinden und **`Color Space`** auf **`Non-Color`** umstellen (`[00:22:45]`, `[00:23:11]`).
   - *Unterschied `OpenGL` vs. `DirectX` (`[00:24:25]`–`[00:24:50]`):* Beide speichern Oberflächenwinkel im RGB-Raum, allerdings mit invertierter Y-Achse (Grün-Kanal). Die falsche Variante lässt Fugen optisch nach außen statt nach innen stehen.
2. `[00:22:57]` **Normal-Map-Node zwischenschalten (*Shader Editor [Object]*):** Per `Shift + A → Vector → Normal Map` einen Umwandlungs-Node zwischen `slate_driveway_nor_gl_2k.exr` und `Principled BSDF` setzen: **`Color`** (gelb) der Textur in **`Color`** (gelb) von *Normal Map* und **`Normal`** (violett) von *Normal Map* in **`Normal`** (violett) von `Principled BSDF` verbinden. Im *Normal Map*-Node die Dropdowns auf **`Object Space`** und **`OpenGL`** prüfen sowie **`Strength`** nach dem Testen wieder auf **`1.0`** belassen (`[00:24:58]`–`[00:25:15]`).
   - *Erwartetes Ergebnis:* Die Steinkanten und feinen Risse erhalten durch Licht- und Schattenberechnung sofort sichtbare räumliche Tiefe.

![Normal Map Node mit OpenGL-Map](screenshots/03_normal_map_gl_vs_dx.jpg)

### Echtes Displacement mit Subdivision Surface (`[00:25:26]`)

Eine Normal Map simuliert Tiefe nur über Licht/Schatten – echte Höhenunterschiede liefert erst die **`slate_driveway_disp_2k.exr`** (*Schwarz-Weiß-Höhenkarte*, `[00:25:45]`–`[00:27:06]`):

1. `[00:26:00]` **Displacement-Node verbinden (*Shader Editor [Object]*):** Eine *Image Texture* mit `Shift + D` duplizieren, **`slate_driveway_disp_2k.exr`** laden, **`Mapping → Vector`** anschließen und **`Color Space: Non-Color`** setzen. Per `Shift + A → Vector → Displacement` (nicht *Vector Displacement*, `[00:26:19]`) einen *Displacement*-Node hinzufügen: **`Color`** (gelb) von `disp` in **`Height`** (grau) des *Displacement*-Nodes stecken und **`Displacement`** (violett) in **`Material Output → Displacement`** (violett) verbinden (`[00:27:33]`, `Object Space` und `Midlevel: 0.500` belassen).
2. `[00:27:43]` **Displacement im Material freischalten (*Properties Editor → Material Properties* [rotes Kugel-Icon]):** Im Unterpanel **`Settings → Surface`** das Dropdown **`Displacement`** von `Bump Only` auf **`Displacement Only`** (oder **`Displacement and Bump`**) umstellen, sonst bewegt sich die Geometrie nicht (`[00:27:48]`).
3. `[00:28:00]` **Subdivision Surface hinzufügen (*Properties Editor → Modifiers* [blaues Schraubenschlüssel-Icon]):** Mit ausgewählter `Plane` auf **`Add Modifier → Generate → Subdivision Surface`** klicken (`[00:28:15]`), die Methode von `Catmull-Clark` auf **`Simple`** umstellen (unterteilt das Mesh gleichmäßig ohne abzurunden und rechnet schneller, `[00:28:34]`–`[00:29:38]`) und **`Levels Viewport`** schrittweise auf **`10`** (Bereich `8`–`10`, optional *Adaptive Subdivision*, `[00:29:51]`) hochdrehen. Anschließend im *3D Viewport (`Object Mode`)* `Rechtsklick` auf die Plane → **`Shade Auto Smooth`** (legt **`Smooth by Angle`**, `Angle: 30°`, unter den Subdivision-Modifier, `[00:30:59]`).
   - *Erwartetes Ergebnis:* Aus einer einzelnen 4-Eck-Fläche entstehen knapp 1,9 Mio. feine Vertices, die sich anhand der Höhenkarte physisch anheben lassen.
4. `[00:30:30]` **Displacement-Höhe skalieren (*Shader Editor → Displacement-Node*):** Den Wert **`Scale`** von `1.000` stark auf **`0.003`** (Bereich `0.001`–`0.004`) reduzieren, da sonst extrem spitze Zacken entstehen (`[00:30:45]`).
   - *Kombination (`[00:31:47]`):* Mit **`Displacement and Bump`** sorgt echtes Displacement für die grobe Steingeometrie, während der *Bump/Normal*-Anteil zusätzlich die feinen Körnchen herausarbeitet.

![Displacement mit Subdivision Surface](screenshots/04_displacement_subd_ergebnis.jpg)

---

## 3. ARM-Maps, Moos in Fugen (AO) & nasse Steine über Coat/Curves (`[00:32:55]`)

### ARM-Map zerlegen (`[00:33:09]`)

Viele Textur-Pakete bündeln drei Graustufen-Maps platzsparend in den drei Farbkanälen einer einzigen **`slate_driveway_arm_2k.exr`**-Datei (`[00:33:30]`–`[00:35:09]`):

1. `[00:34:28]` **ARM-Map laden & aufsplitten (*Shader Editor [Object]*):** Eine *Image Texture* per `Shift + D` duplizieren, **`slate_driveway_arm_2k.exr`** laden, **`Mapping → Vector`** anschließen und **`Color Space: Non-Color`** einstellen. Per `Shift + A → Converter → Separate Color` (`Mode: RGB`) einen Kanal-Splitter platzieren und **`Color`** (gelb) der ARM-Textur in **`Color`** (gelb) von *Separate Color* stecken:
   - **`Red`** = **A**mbient Occlusion (Kontaktschatten in Fugen)
   - **`Green`** = **R**oughness (kann die separate `rough`-Map ersetzen, `[00:36:25]`)
   - **`Blue`** = **M**etallic → **`Blue`** (grau) direkt in **`Principled BSDF → Metallic`** (grau) verbinden (bei Stein fast komplett schwarz, `[00:35:40]`–`[00:36:17]`).
   - *Erwartetes Ergebnis:* Alle drei Datenkanäle stehen einzeln als Graustufen-Ausgänge zur Verfügung, ohne drei getrennte Bilddateien zu laden.

![ARM-Map mit Separate Color Node](screenshots/05_arm_map_separate_color.jpg)

### Ambient Occlusion kreativ nutzen: Moos in den Steinfugen (`[00:36:44]`)

- *Hintergrund (`[00:38:15]`–`[00:39:51]`):* Ursprünglich simulierte *Ambient Occlusion* weiche Kontaktschatten in Ritzen für ältere Renderer. In *Cycles* braucht man sie dafür nicht mehr, kann sie aber hervorragend als **Maske** für Schmutz oder Moos in Vertiefungen einsetzen (`[00:39:53]`).
1. `[00:37:05]` **Farb-Mix-Node zwischenschalten (*Shader Editor [Object]*):** Per `Shift + A → Color → Mix` einen Mix-Node hinzufügen, im Dropdown den Datentyp **`Color`** belassen (`Clamp Result` und `Clamp Factor` aktiv). **`Color`** (gelb) von `slate_driveway_diff_2k.exr` in **`A`** (gelb) stecken, im Farbfeld **`B`** (gelb) ein dunkles Moos-Grün wählen und **`Result`** (gelb) in **`Principled BSDF → Base Color`** (gelb) verbinden.
2. `[00:40:29]` **AO-Kanal invertieren (*Shader Editor [Object]*):** Per `Shift + A → Color → Invert Color` (`Factor = 1.000`) den Ausgang **`Red`** (grau) von *Separate Color* in **`Color`** (gelb) von *Invert Color* stecken, damit die dunklen Fugen weiß (`= 1.0`) werden (`[00:40:38]`–`[00:40:50]`).
3. `[00:41:06]` **Kontrast der Maske schärfen (*Shader Editor [Object]*):** Per `Shift + A → Color → Brightness/Contrast` (`Brightness: 5.000`, `Contrast: 11.000`) zwischenschalten: **`Color`** von *Invert Color* → **`Color`** (*Brightness/Contrast*) → **`Color`** in **`Factor`** (grau) des *Mix*-Nodes (`[00:48:03]`–`[00:48:19]`).
   - *Erwartetes Ergebnis:* Nur die tiefsten Steinfugen werden als Moos-Maske (`Factor ≈ 1`) grün eingefärbt, während die erhöhten Schieferplatten grau bleiben.

![Moos in den Fugen über AO-Maske](screenshots/06_ao_moos_fugen_mix_color.jpg)

### Feuchte / nasse Steine über Roughness, RGB Curves & Coat (`[00:49:25]`)

1. `[00:51:43]` **Coat-Schicht aktivieren (*Shader Editor → `Principled BSDF`*):** Das Panel **`Coat`** aufklappen und **`Weight`** auf **`1.000`** setzen (`IOR: 1.500` belassen) – das legt eine Art Klarlack- bzw. dünne Wasserschicht über das Material, ohne die trockenen Basis-Werte zu überschreiben (`[00:51:50]`).
2. `[00:52:10]` **Nässe-Maske über Kurve & Kontrast steuern (*Shader Editor [Object]*):** Per `Shift + A → Color → RGB Curves` sowie `Shift + A → Color → Brightness/Contrast` anlegen. **`Color`** von `slate_driveway_rough_2k.exr` (alternativ `Green` von *Separate Color*) in **`Color`** von **`RGB Curves`** stecken (dort eine S-Kurve formen, `[00:53:08]`), von dort in **`Color`** von **`Brightness/Contrast`** (`Brightness: 9.000`, `Contrast: 18.500`) und dessen **`Color`**-Ausgang in **`Principled BSDF → Coat → Roughness`** (grau) führen (`[01:05:10]`–`[01:05:27]`).
   - *Erwartetes Ergebnis:* Die Steinoberflächen glänzen wie frisch beregnet, während vertiefte Fugen matter bleiben.
   - *Troubleshooting-Tipp (`[00:55:17]`–`[00:56:15]`):* Wenn die Plane beim direkten Vorschau-Verkabeln eines Nodes in den `Material Output → Surface` plötzlich unsichtbar/transparent wird, liegt das daran, dass aktives **`Displacement`** im Vorschaumodus kollidiert – für die reine Masken-Vorschau kurz das Kabel an **`Material Output → Displacement`** abziehen.

![Nasse Steine über Coat und Brightness/Contrast](screenshots/07_nasse_steine_rgb_curves_coat.jpg)

---

## 4. Lichtarten & klassisches 3-Punkt-Licht-Setup (`[01:05:45]`)

Ab `[01:05:45]` wechselt der Kurs von Materialien zur **Beleuchtung** für Produktvisualisierungen: Zuerst im **Outliner** alle vorhandenen Test-Lichter (`Point`, `Point.001`) über das **Augen-Icon** (Viewport) und **Kamera-Icon** (Render) deaktivieren, damit nur noch das neue Setup leuchtet (`[01:06:34]`–`[01:07:34]`).

### Die vier Lichtobjekte in Blender (`[01:08:29]`–`[01:10:27]`)

Erstellbar über *3D Viewport (`Object Mode`) → `Shift + A → Light`* oder umschaltbar im *Properties Editor → Object Data Properties* (grünes Licht-Icon) unter *Light*:

- **Point:** Punktlicht, strahlt gleichmäßig kugelförmig in alle Richtungen ab (`[01:09:27]`).
- **Sun:** Parallele Lichtstrahlen unabhängig von der Position – ideal für direktes Sonnenlicht mit gleichmäßig scharfen Schatten (`[01:09:34]`–`[01:10:15]`).
- **Spot:** Kegelförmiger Lichtstrahl (wie ein Theater- oder Konzertscheinwerfer, `[01:10:17]`).
- **Area:** Flächenlicht (wie eine Studio-Softbox) – Standard für Produktshots, da Form (`Rectangle`, `Disk`, `Square`) und Größe weiche, kontrollierbare Reflexe erzeugen (`[01:09:01]`–`[01:10:47]`).

### 3-Punkt-Licht-Setup mit Area Lights aufbauen (`[01:11:07]`)

![Area Lights im 3-Punkt-Licht-Setup](screenshots/08_drei_punkt_licht_area_lights.jpg)

1. `[01:11:25]` **Key Light (`Area` – Hauptlicht vorne links) anlegen (*3D Viewport → Object Mode*, Draufsicht `Numpad 7`):** Mit `Shift + A → Light → Area` ein erstes Flächenlicht erzeugen. Zuerst mit `R → Y → 90` + `Enter` senkrecht aufstellen (`[01:11:32]`), dann im *Properties Editor → Object Data Properties* (grünes Licht-Icon) **`Shape: Rectangle`**, **`Size X: 15 cm`**, **`Y: 7 cm`** einstellen und **`Power`** auf **`1`–`2 W`** herunterregeln, da die Objekte nur zentimetergroß sind (`[01:13:00]`–`[01:13:45]`).
2. `[01:11:45]` **Key Light ausrichten (*3D Viewport → Object Mode*):** Das Licht per **`G` → `Shift + Z`** nur in der XY-Ebene seitlich vorne links vor die Szene schieben und per `R → Z` schräg auf die Objekte drehen (die lange gelbe Linie zeigt immer die Leuchtrichtung an, `[01:12:40]`). Danach im *Viewport-Header* die *Transform Orientation* von `Global` auf **`Local`** umstellen, mit `R → Y` leicht nach unten neigen (`[01:13:58]`–`[01:14:07]`) und wieder auf `Global` zurückstellen.
3. `[01:12:12]` **Fill Light (`Area.001` – Aufhelllicht vorne rechts) duplizieren:** `Area` markieren, `Shift + D` drücken, mit `Shift + Z` auf die rechte Seite schieben, per `R → Z` zur Szene drehen (im Screenshot `109°` um `Z`) und unter `Local` per `R → Y` nach unten neigen; im *Object Data Properties*-Panel `Power` schwächer als beim Key Light (z. B. `1 W`) einstellen.
4. `[01:15:14]` **Back / Rim Light (`Area.002` – Spitzlicht hinten) setzen:** Eines der Lichter per `Shift + D` duplizieren, mit `G → Shift + Z` hinter die Objekte schieben, per `G → Z` etwas höher setzen und per `R → Z` sowie `Local → R → Y` von hinten oben leicht nach vorne unten leuchten lassen (`[01:18:42]`–`[01:19:37]`). Im *Object Data Properties*-Panel **`Shape: Rectangle`**, **`Size X: 15 cm`**, **`Y: 15 cm`** und **`Power: 2.000`** einstellen.
   - *Rollenverteilung & Lichtfarben (`[01:19:50]`–`[01:22:51]`, im Panel `Light → Color`):*
     - **Key Light (`Area`, links):** Etwas heller, leicht **warme** Lichtfarbe (definiert Hauptschatten).
     - **Fill Light (`Area.001`, rechts):** Schwächer, leicht **kühle** Farbe (hellt dunkle Schattenpartien sanft auf, ohne sie komplett auszulöschen, `[01:21:17]`).
     - **Back / Rim Light (`Area.002`, hinten):** Leicht **lila/violett** (vgl. Screenshot 09), zeichnet eine helle Lichtkante (*Rim*) um die Silhouetten und trennt die Objekte räumlich vom Hintergrund (`[01:18:00]`–`[01:18:31]`).
   - *Erwartetes Ergebnis:* Die Szene besitzt klare Plastizität, definierte Licht-Schatten-Übergänge und leuchtende Kantenreflexe auf den metallischen und grünen Objekten.

![Ergebnis des 3-Punkt-Lichts mit Farbtemperatur](screenshots/09_drei_punkt_licht_farbig_ergebnis.jpg)

---

## 5. Nach der Pause: Hohlkehle, Fresnel-Boden & Hintergrundlichter (`[01:45:03]`)

Nach der Pause (`[01:23:32]`–`[01:45:03]`) wird die flache Boden-Plane in eine professionelle Studio-**Hohlkehle** ohne harten Horizont-Knick verwandelt (`[01:46:41]`–`[01:49:27]`):

1. `[01:47:10]` **Boden-Plane auswählbar machen & vergrößern (*Outliner → `Scene Presets` → `Boden`*, dann *3D Viewport [Object Mode]*):** Falls `Boden` im *Outliner* gesperrt ist, das **Select-Icon (Pfeil)** rechts daneben anklicken (`[01:47:01]`), `Boden` auswählen, mit `S` stark vergrößern und per `R → Z` leicht in Richtung Kamera ausrichten (`[01:47:12]`).
2. `[01:47:24]` **Rückwand nach oben extrudieren (*3D Viewport → Edit Mode [`Tab`] → Edge Select [`2`]*):** Die **hintere horizontale Kante** des Bodens per `Linksklick` markieren, **`E` → `Z`** drücken, die Maus senkrecht nach oben ziehen und per `Linksklick` bestätigen (`[01:47:32]`).
3. `[01:47:47]` **Hohlkehle abrunden & glätten (*Edit Mode → Edge Select [`2`]*):** Die **untere horizontale Knick-Kante** zwischen Boden und Rückwand per `Linksklick` markieren, **`Ctrl + B`** (Bevel) drücken, die Maus für einen weiten Bogen ziehen und mit dem **Mausrad nach oben auf `64 Segments`** abrunden (`Linksklick` zum Bestätigen). Danach mit **`Tab`** in den *Object Mode* zurückkehren, `Rechtsklick` → **`Shade Auto Smooth`** (`Angle: 30°`) aktivieren (`[01:48:14]`) und die Hohlkehle bei Bedarf entlang der lokalen Breite (`S → X → X`) verbreitern (`[01:48:47]`).
   - *Erwartetes Ergebnis:* Eine nahtlos geschwungene Studio-Rückwand ohne sichtbare Horizontkante.

![Modellierte Hohlkehle als Studio-Backdrop](screenshots/10_hohlkehle_studio_backdrop.jpg)

4. `[01:49:39]` **Material der Hohlkehle (`Material.010`, *Workspace: Shading → Shader Editor [Object]*):** Im `Principled BSDF` **`Base Color`** auf ein dunkles Anthrazit setzen und **`Metallic = 1.000`** einstellen. Für winkelabhängige Bodenreflexionen per `Shift + A → Input → Fresnel` (`IOR = 1.500`) und `Shift + A → Color → Mix` hinzufügen: Im *Mix*-Node den Datentyp von `Color` auf **`Float`** umstellen, **`Clamp Factor`** anhaken, **`Factor = 0.389`** und **`B = 0.600`** setzen. **`Factor`** (grau) von *Fresnel* in **`A`** (grau) des *Mix*-Nodes stecken und **`Result`** (grau) in **`Principled BSDF → Roughness`** (grau) verbinden (`[01:50:11]`–`[01:51:54]`).
   - *Erwartetes Ergebnis:* Der dunkle Metallboden bleibt insgesamt angenehm matt (`B = 0.600`), zeigt aber in flachen Betrachtungswinkeln stärkere Spiegelungen.

![Fresnel-Material der Hohlkehle](screenshots/11_hohlkehle_fresnel_shader.jpg)

5. `[01:52:16]` **Hintergrundlichter (`Area.003` & `Area.004`, *Layout mit zwei 3D-Viewports*):** Über eine Ecke des *3D Viewports* ein zweites 3D-Fenster aufziehen (oben Kamera-Renderansicht, unten freie Arbeitsansicht). Eines der Area Lights per `Shift + D` duplizieren (`Area.003`), hinter die Szene vor die Rückwand schieben und auf die Wand richten; im *Properties Editor → Object Data Properties* **`Shape: Disk`**, **`Size: 15 cm`**, **`Power: 10.000`** und eine **lila** Farbe setzen. Erneut mit `Shift + D` ein zweites Licht (`Area.004`) auf der anderen Seite platzieren (`Shape: Disk`, `Size: 15 cm`, `Power: 10.000`, **`Color`**: leichtes Cyan **`#D6FFFB`**), sodass sanfte Farbverläufe auf die Hohlkehle fallen, ohne den Vordergrund zu überstrahlen (`[01:53:25]`–`[01:57:12]`).
   - *Erwartetes Ergebnis:* Statt eines schwarzen Hintergrunds entsteht ein weicher lila-cyanfarbener Studio-Verlauf hinter den Objekten.

![Zusätzliche Hintergrundlichter auf die Hohlkehle](screenshots/12_hintergrund_lichter_hohlkehle.jpg)

---

## 6. Kamera anlegen & mit „Camera to View“ ausrichten (`[01:57:27]`)

1. `[01:57:29]` **Kamera anlegen & gegen Verschieben sperren (*3D Viewport [Object Mode]* & *Outliner*):** Mit `Shift + A → Camera` eine neue Kamera (`Camera.001`) erstellen, im *Outliner* per Drag & Drop in die Collection **`Scene Presets`** verschieben und dort das **Select-Icon** (Pfeil rechts neben `Camera.001`) deaktivieren, damit man sie später nicht versehentlich anklickt oder verschiebt (`[01:58:00]`–`[01:58:09]`).
2. `[01:58:29]` **Aktive Szenenkamera festlegen (*Properties Editor → Scene Properties* [Kegel-/Kugel-Icon]):** Im Panel **`Scene → Camera`** auf **`Camera.001`** umstellen und im *3D Viewport* **`Numpad 0`** (*View → Cameras → Active Camera*) drücken, um durch das Kameraobjektiv zu blicken (`[01:58:44]`).
3. `[01:59:36]` **Kamera per Viewport steuern (*3D Viewport → N-Panel → View → View Lock*):** Mit **`N`** die rechte Seitenleiste öffnen, im Tab **`View`** das Panel **`View Lock`** aufklappen und den Haken bei **`Camera to View`** setzen (`[01:59:40]`).
   - *Effekt:* Jetzt kannst du im Viewport ganz normal mit *Mittlerer Maustaste* (Drehen), *Shift + Mittlere Maustaste* (Schwenken) und *Mausrad* (Zoomen) navigieren, und die echte Szenenkamera folgt deinen Bewegungen live (`[01:59:53]`–`[02:00:12]`).
4. `[02:00:19]` **Camera to View wieder sperren (*N-Panel → View → View Lock*):** Sobald der Bildausschnitt passt, den Haken bei **`Camera to View` sofort wieder deaktivieren**, damit du die Kamera beim Weiterarbeiten nicht aus Versehen verstellst!

![Kamera ausrichten mit Camera to View](screenshots/13_kamera_einrichten_camera_to_view.jpg)

---

## 7. HDRIs von Poly Haven, World-Shader & „Shadow Catcher“ (`[02:01:40]`)

Wer nicht jedes Studio-Licht manuell setzen möchte, kann die Szene alternativ über eine **HDRI** (*High Dynamic Range Image*, 360°-Panorama mit extrem großem Belichtungs-Dynamikumfang) beleuchten (`[02:02:00]`–`[02:03:53]`):

### HDRI im World-Shader einbinden (`[02:04:45]`)

1. `[02:03:51]` **Studio-HDRI herunterladen (*Browser → polyhaven.com/hdris*):** Auf **polyhaven.com → HDRIs** ein Studio-HDRI (z. B. `ferndale_studio_12_4k.exr` als 4K EXR) herunterladen (`[02:03:56]`).
2. `[02:04:47]` **Auf World-Shader wechseln (*Shader Editor → Header*):** Oben links im *Shader Editor* das Dropdown von `Object` auf **`World`** umschalten (`[02:05:05]`).
3. `[02:05:37]` **Environment Texture anschließen (*Shader Editor [World]*):** Statt einer normalen *Image Texture* per `Shift + A → Texture → Environment Texture` (`Equirectangular`) hinzufügen – nur diese wickelt 360°-Kugelpanoramen korrekt ab. Über **`Open`** `ferndale_studio_12_4k.exr` laden (`Color Space: Linear Rec.709` belassen), **`Color`** (gelb) in **`Background → Color`** (gelb, **`Strength = 1.000`**) und **`Background`** (grün) in **`World Output → Surface`** (grün) verbinden (`[02:07:37]`).
4. `[02:06:15]` **HDRI-Ausrichtung drehbar machen (*Shader Editor [World]*):** `Shift + A → Input → Texture Coordinate` und `Shift + A → Vector → Mapping` (`Type: Point`) davor setzen: **`Generated`** (violett) → **`Mapping → Vector`** → **`Vector`** der *Environment Texture*. Über **`Rotation Z`** (z. B. **`162°`**) lässt sich das komplette Studio-Licht nun einfach um die Szene drehen (`[02:08:53]`–`[02:09:34]`).
5. `[02:07:54]` **Manuelle Lampen deaktivieren (*Outliner*):** Alle manuellen Lampen (`Area` bis `Area.004`) markieren, mit `M` in eine neue Collection **`Lichtsetup`** packen und deren Checkbox deaktivieren, damit ausschließlich das HDRI leuchtet (`[02:08:09]`).
   - *Erwartetes Ergebnis:* Die Szene wird realistisch von den weichen Studio-Softboxen und der Raumumgebung des 360°-Panoramas ausgeleuchtet.

![World-Shader mit HDRI Environment Texture](screenshots/14_world_hdri_environment_texture.jpg)

### Außen-HDRI & „Shadow Catcher“ (`[02:14:15]`)

Eine geschlossene Studio-Hohlkehle blockiert bei aktiviertem HDRI das Umgebungslicht (`[02:09:40]`–`[02:10:05]`). Um Objekte direkt auf den fotografierten Boden eines Außen-HDRIs (hier `meadow_2_4k.exr`, `Rotation Z: 155°` im *World*-Shader) zu stellen (`[02:15:47]`):

1. `[02:14:15]` **Hohlkehle ausblenden & Hilfsboden erstellen (*Outliner* & *3D Viewport [Object Mode]*):** Die Hohlkehle (`Boden`) über Augen- und Kamera-Icon ausblenden und unter den Objekten per `Shift + A → Mesh → Plane` eine große einfache Boden-Plane (`Plane.001`) hinzufügen.
2. `[02:14:34]` **Shadow Catcher aktivieren (*Properties Editor → Object Properties* [oranges Quadrat-Icon]):** Mit ausgewählter `Plane.001` im Panel **`Visibility → Mask`** den Haken bei **`Shadow Catcher`** setzen.
   - *Effekt:* Die Plane wird selbst unsichtbar und fängt ausschließlich die Schatten und Spiegelungen der Objekte auf dem HDRI-Hintergrund auf (`[02:14:40]`–`[02:14:57]`).
3. `[02:17:08]` **Unerwünschte Eigen-Reflexion ausblenden (*Object Properties → Visibility → Ray Visibility*):** Direkt darunter die Häkchen für **`Diffuse`**, **`Glossy`** und **`Transmission`** entfernen (`Camera`, `Volume Scatter`, `Shadow` und `Raycast` bleiben aktiv), damit sich die unsichtbare Hilfs-Plane nicht fälschlicherweise in der Glas-Seifenblase oder den Metallwürfeln spiegelt (`[02:17:13]`–`[02:17:38]`).
   - *Erwartetes Ergebnis:* Alle Objekte stehen scheinbar direkt auf der Wiese des Außen-HDRIs und werfen passende Schlagschatten ohne sichtbare Grauebene.

![Shadow Catcher und Ray Visibility](screenshots/15_shadow_catcher_ray_visibility.jpg)

---

## 8. Volumen-Nebel im Studio verfeinern (`[02:18:37]`)

Zurück im manuellen **Studio-Lichtsetup** (im *Shader Editor [World]* HDRI-Verbindung lösen / Hintergrund schwarz, im *Outliner* `Plane.001` ausblenden, Hohlkehle `Boden` und Collection `Lichtsetup` wieder aktivieren, `[02:18:59]`–`[02:19:21]`) wird das bestehende **`Volume`**-Objekt im *Outliner* ausgewählt (`Material.007`), um sanfte Lichtkegel und Atmosphäre in den Studio-Shot zu bringen (`[02:19:40]`–`[02:22:49]`):

1. `[02:20:01]` **Grundfarbe & Emission prüfen (*Shader Editor [Object] → `Principled Volume`*):** `Emission Strength` bleibt auf `0.000` (Blackbody ebenfalls aus); das Farbfeld **`Color`** wird auf reines Weiß gestellt (`Volume` → `Material Output → Volume`).
2. `[02:21:25]` **Dichte per Mix-Node stark ausdünnen (*Shader Editor [Object]*):** Per `Shift + A → Color → Mix` einen Mix-Node zwischen `Brightness/Contrast` (`Brightness: 0.500`, `Contrast: 1.000`, gespeist von `Noise Texture → Factor`) und `Principled Volume` schalten. Im *Mix*-Node den Datentyp von `Color` auf **`Float`** umstellen, **`Clamp Factor`** anhaken, **`Factor = 0.900`** und **`B = 0.000`** setzen. **`Color`** von *Brightness/Contrast* in **`A`** (grau) stecken und **`Result`** (grau) in **`Principled Volume → Density`** (grau) verbinden.
   - *Warum dieser Mix-Trick?* Ohne Abmischung wäre der Nebel viel zu dicht; bei `Factor = 0.900` werden `90 %` des Werts auf `0.000` gedrückt, sodass nur ein ganz subtiler Dunst übrig bleibt, der Lichtstrahlen weich zeichnet (`[02:21:34]`–`[02:22:36]`).

![Volume-Shader mit Mix-Node für feinen Dunst](screenshots/16_volume_shader_nebel_setup.jpg)

---

## 9. Kamera-Einstellungen: Brennweite, Shift & Depth of Field (`[02:23:05]`)

Im *Outliner* **`Camera.001`** auswählen (ggf. kurz das Select-Icon wieder aktivieren) und im **Properties Editor → Object Data Properties** (grünes Kamera-Icon) die wichtigsten fotografischen Parameter einstellen (`[02:23:19]`):

- **Lens → Type (`[02:23:37]`):** **`Perspective`** für realistische Perspektive oder **`Orthographic`** für technische Ansichten ohne stürzende Linien (`[02:23:44]`).
- **Lens → Focal Length (`[02:25:00]`):** Brennweite bezogen auf `36 mm Fullframe` (`18 mm` = starkes Weitwinkel, hier **`70 mm`** als leichter Telebereich für weniger Verzerrung und schönere Verdichtung, `[02:25:38]`–`[02:25:44]`).
- **Lens → Shift X / Y (`[02:25:47]`):** Verschiebt das Bildausschnitt-Fenster auf dem Sensor, ohne die Kamera zu drehen (ideal bei bereits animierten Kamerafahrten, `[02:25:55]`–`[02:26:23]`).
- **Camera → Sensor Fit / Size (`[02:26:32]`):** `Sensor Fit: Auto`, standardmäßig **`Size: 36 mm`** (*Fullframe* / Kleinbild); Presets für APS-C, Handy etc. im Preset-Menü verfügbar.
- **Depth of Field (Tiefenschärfe, `[02:27:22]`):**
  1. `[02:28:32]` Die Checkbox **`Depth of Field`** anhaken und **`Focus Distance`** auf die vorderen Objekte einstellen (hier **`20 cm`** eintippen; alternativ über die Pipette bei *Focus on Object* direkt ein Vordergrund-Objekt im Viewport anklicken).
  2. `[02:27:50]` Das Unterpanel **`Aperture`** aufklappen und **`F-Stop`** (Blendenzahl) anpassen: Da die Szene im echten Zentimeter-Maßstab (`20–30 cm` Abstand, Makro-Bereich) gebaut ist, wird bei `F-Stop = 2.8` fast alles unscharf (`[02:28:54]`–`[02:29:08]`).
  3. `[02:30:04]` Deshalb **`F-Stop`** auf **`28.0`** bis **`32.0`** (in Screenshot 17: `32.0`) hochdrehen – in Blender gibt es keine Beugungsunschärfe, sodass die vorderen Objekte gestochen scharf bleiben und der Hintergrund angenehm weich abfällt (`[02:30:08]`–`[02:30:31]`).

![Kamera-Einstellungen mit Brennweite und Depth of Field](screenshots/17_kamera_brennweite_depth_of_field.jpg)

---

## 10. Render Engines im Vergleich: EEVEE vs. Cycles & Bild-Export (`[02:31:35]`)

Im **Properties Editor → Render Properties** (Kamera-/Monitor-Icon) stehen unter **`Render Engine`** zwei sehr unterschiedliche Render Engines zur Wahl (`[02:31:45]`):

### EEVEE (Schneller Echtzeit-Rasterizer mit Raytracing-Modulen, `[02:31:55]`)

- `[02:32:43]` **Engine umschalten:** `Render Engine` auf **`EEVEE`** stellen (arbeitet ähnlich wie Game Engines, berechnet Licht/Schatten stark vor und ist dadurch extrem schnell).
- `[02:33:18]` **Sampling → Render:** Standard `64` für finale Einzelbilder deutlich erhöhen (z. B. auf **`1024`** Samples), damit Schatten nicht körnig bleiben (`[02:34:22]`).
- `[02:34:38]` **Shadows:** Aktiv lassen (`Rays: 3`, `Steps: 6`, `Resolution: 1.000`; Hinweis: In EEVEE lassen sich Schatten bei Bedarf auch pro Lampe abschalten, in Cycles nicht, `[02:35:10]`).
- `[02:35:48]` **Raytracing aktivieren (*Render Properties → Raytracing*):** Checkbox **`Raytracing`** anhaken, **`Method: Screen-Trace`** und **`Resolution: 1:1`** (statt `1:2`) wählen; darunter **`Denoising`** und **`Fast GI Approximation`** aktiv lassen (`[02:37:17]`–`[02:39:43]`).
  - *Erwartetes Ergebnis:* EEVEE berechnet echte Szenen-Reflexionen (z. B. auf dem Metallwürfel), braucht bei Glas aber noch eine Material-Freigabe.

![EEVEE Render-Einstellungen mit Raytracing](screenshots/18_eevee_render_settings_raytracing.jpg)

- **EEVEE-Stolperfalle bei Glas/Transmission (`[02:41:09]`–`[02:42:45]`):** Transparente Objekte wie die Seifenblase (`Sculpting.002`) bleiben in EEVEE zunächst schwarz/undurchsichtig. Erst wenn du `Sculpting.002` im *Outliner* auswählst und in den **Properties Editor → Material Properties → Settings → Surface** (`Render Method: Dithered`) den Haken bei **`Raytraced Transmission`** setzt, bricht EEVEE das Licht durch das Objekt hindurch (`[02:41:44]`–`[02:42:16]`). *(Zudem unterstützt EEVEE in den Material-Settings kein `Displacement Only`, `[02:42:58]`–`[02:43:55]`.)*

![Raytraced Transmission im Material für EEVEE](screenshots/19_eevee_raytraced_transmission.jpg)

### Cycles (Physikalischer Path-Tracer für finalen Realismus, `[02:44:08]`)

1. `[02:44:46]` **Cycles aktivieren & Sampling einstellen (*Render Properties → Render Engine: `Cycles`* → `Sampling → Render`):** Kombination aus **`Noise Threshold = 0.01`** (Checkbox aktiv), **`Max Samples = 4096`** und optionalem **`Time Limit`** (z. B. `3 s` pro Frame für Animationen, `0 s` = aus) setzen – was zuerst erreicht wird, beendet das Bild (`[02:45:23]`–`[02:46:12]`). **`Denoise`** bleibt angehakt (`[02:46:13]`).
2. `[02:46:44]` **Light Paths → Max Bounces steuern (*Render Properties → Light Paths*):** Steuert, wie oft virtuelle Lichtstrahlen reflektiert/gebrochen werden dürfen, bevor sie verworfen werden (`[02:47:04]`–`[02:47:59]`).
   - Über das **Preset-Menü** (Listen-Symbol rechts im `Light Paths`-Header) bietet sich **`Limited Global Illumination`** (ohne Volume) oder **`Fast Global Illumination`** (mit Volume) für schnelles Arbeiten an, während **`Full Global Illumination`** (setzt `Total`, `Diffuse`, `Glossy`, `Transmission`, `Volume` und `Transparent` jeweils auf **`32`**) maximale Lichtbrillanz bei Glas und Metall liefert (`[02:48:47]`–`[02:49:30]`).
   - *Erwartetes Ergebnis:* Glasblase und Spiegelwürfel zeigen mehrfach gebrochene, physikalisch korrekte Reflexionen und Transmissionen.

![Cycles Sampling und Light Paths](screenshots/20_cycles_sampling_light_paths.jpg)

### Finales Bild rendern & speichern (`[02:51:35]`)

1. `[02:51:36]` **Auflösung & Dateiformat prüfen (*Properties Editor → Output Properties* [Drucker-Icon]):** Unter `Format → Resolution X / Y` (z. B. `1920 × 1080`) und `Output → File Format` (`PNG`) die gewünschten Exportwerte kontrollieren.
2. `[02:51:58]` **Rendering starten (*Oberes Hauptmenü → `Render → Render Image`* oder `F12`):** Das finale Bild im sich öffnenden **`Blender Render`**-Fenster vollständig durchrechnen lassen.
3. `[02:53:17]` **Bild exportieren (*Blender Render-Fenster → Menü `Image → Save As...`*):** Nach Abschluss oben links auf **`Image → Save As`** (`Shift + Alt + S`) klicken, einen Dateinamen vergeben und das PNG für die Abgabe auf ILIAS speichern (`[02:53:29]`).

![Finales Cycles-Rendering im Render-Fenster](screenshots/21_render_image_output.jpg)

---

## 11. Shortcut- & Parameter-Cheat-Sheet

| Shortcut / Bereich | Funktion / Wichtiger Parameter |
| :--- | :--- |
| `polyhaven.com` | Kostenlose CC0-Texturen (2K EXR) & 360°-HDRIs |
| **Color Space: `Non-Color`** | Pflicht für **alle** Bild-Maps außer der reinen Farb-Textur (*Diffuse*) |
| **Normal Map Node** | `OpenGL` (`..._nor_gl`) verwenden, `Object Space`, `Strength = 1.0` |
| **Displacement** | `Displacement` Node (`Scale ≈ 0.003`) + *Material Settings → Displacement and Bump* + *Subdivision Surface (`Simple`)* |
| **ARM-Map (`Separate Color`)** | **R** = Ambient Occlusion, **G** = Roughness, **B** = Metallic |
| `G` → `Shift + Z` | Objekt/Licht nur in der **XY-Ebene** verschieben |
| `Ctrl + B` (im Edit Mode) | Bevel auf Kante anwenden (Mausrad: `64` Segmente für weiche **Hohlkehle**) |
| `Numpad 0` | Ansicht durch die aktive **Szene-Kamera** |
| `N` → *View → Camera to View* | Kamera direkt über Viewport-Navigation ausrichten (**danach wieder deaktivieren!**) |
| **World → Environment Texture** | 360°-HDRI (`Equirectangular`) einbinden; über *Mapping → Rotation Z* drehbar |
| **Visibility → Shadow Catcher** | Hilfs-Plane fängt nur Schatten/Spiegelungen auf (ideal für Außen-HDRIs; *Glossy/Transmission* in *Ray Visibility* aus) |
| **Kamera (`Depth of Field`)** | `Focal Length = 70 mm`, `Focus Distance = 20 cm`, `F-Stop = 28`–`32` für Makro-Szenen |
| **EEVEE (Glas/Spiegelung)** | `Raytracing` (`Screen-Trace`, `1:1`) + im Material **`Raytraced Transmission`** aktivieren |
| `F12` (*Render → Render Image*) | Finales Rendering starten; anschließend über `Image → Save As` exportieren |

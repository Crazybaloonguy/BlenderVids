# Blender 5.2 – Teil 6b: Displacement-Feinschliff, Volume-Shader, UV-Mapping & Texture Paint

- **Quelle:** `D:\BlenderVids\Video_2026-11-10_17-43-30.mp4`
- **Videodauer:** `01:11:29`
- **Erkannte Software-Version:** **Blender 5.2.0 LTS** (Fortsetzung von `uebung-001.blend`)
- **Ziel des Teils:** Das *Displacement* des Glas-Metall-Materials aus Teil 6a sauber auf den Metallanteil begrenzen und über *Brightness/Contrast* sowie *RGB Curves* extrem fein dosieren, **Principled Volume** (am Objekt und als globaler Szenen-Nebel mit *God Rays*) sowie ein innenliegendes **Point Light** einsetzen, anschließend **UV-Maps** und **Texture Paint** für eigene *Base Color*-, *Roughness*- und *IOR*-Maps nutzen und den Node-Baum mit **Node Arrange** strukturieren.

> [!NOTE]
> **Einordnung im Kurs:** Dieser Teil schließt nahtlos an Teil 6a an und vollendet das Kapitel *Materialien & Texturen*. Ab `[00:00:00]` wird zunächst das *Displacement* des Glas-Metall-Kugel-Shaders (`Cube` / `Cube.005`, `Material.006`) korrigiert. Ab `[00:17:49]` folgen **Volume-Shader** und ein **Punktlicht** im Kugelinneren, ab `[00:42:53]` **UV-Editing & Texture Paint** am Testwürfel (`Cube.002`). Von `[01:05:06]` bis `[01:11:29]` wird das Add-on **Node Arrange** getestet, bevor organisatorische Hinweise zur Abgabe (Ilias) und ein Ausblick auf nächste Woche (*Licht, Rendering, Kameras*) den Teil abschließen.

---

## Inhaltsverzeichnis

1. [Glas-Metall-Shader entwirren & Displacement-Maskierung (`[00:00:00]`)](#1-glas-metall-shader-entwirren--displacement-maskierung-000000)
2. [Displacement-Stärke bändigen: Clamp, Brightness/Contrast & RGB Curves (`[00:08:44]`)](#2-displacement-stärke-bändigen-clamp-brightnesscontrast--rgb-curves-000844)
3. [Volume Shader Grundlagen: Principled Volume an der Kugel (`[00:17:49]`)](#3-volume-shader-grundlagen-principled-volume-an-der-kugel-001749)
4. [Alternative zum Kugel-Volumen: Point Light im Inneren (`[00:25:42]`)](#4-alternative-zum-kugel-volumen-point-light-im-inneren-002542)
5. [Szenen-Nebel & Lichtstrahlen mit Volume-Sphäre und Noise (`[00:32:40]`)](#5-szenen-nebel--lichtstrahlen-mit-volume-sphäre-und-noise-003240)
6. [Testwürfel, UV-Map verstehen & neue Bildtextur anlegen (`[00:42:53]`)](#6-testwürfel-uv-map-verstehen--neue-bildtextur-anlegen-004253)
7. [Texture Paint & Shading verbinden (Base Color) (`[00:51:06]`)](#7-texture-paint--shading-verbinden-base-color-005106)
8. [Praxis-Anwendungen: Abnutzung über Roughness & variables Glas über IOR (`[00:55:29]`)](#8-praxis-anwendungen-abnutzung-über-roughness--variables-glas-005529)
9. [Node Arrange Add-on & Ausblick auf Licht, Rendering und Abgabe (`[01:05:06]`)](#9-node-arrange-add-on--ausblick-auf-licht-rendering-und-abgabe-010506)
10. [Vollständiger Node-Tree (Referenz)](#10-vollständiger-node-tree-referenz)
11. [Shortcut- & Parameter-Cheat-Sheet](#11-shortcut---parameter-cheat-sheet)

---

## 1. Glas-Metall-Shader entwirren & Displacement-Maskierung (`[00:00:00]`)

Wechsle in den Workspace **Shading** und klicke im **Outliner** (oben rechts) oder im **3D Viewport** das Kugel-Objekt **`Cube`** (Mesh-Datenblock `Cube.005`) an, sodass im unteren **Shader Editor** (Modus *Object*, *Slot 1*) das Material **`Material.006`** erscheint (`[00:03:01]`):

- **Metall-Strang (oberer Eingang des äußeren `Mix Shader`):** Ein `Metallic BSDF` (*Multiscatter GGX*, *F82 Tint*, `Roughness: 0.295`) am oberen `Shader`-Eingang und ein `Glossy BSDF` (*Multiscatter GGX*, hellgrün) am unteren `Shader`-Eingang werden im inneren `Mix Shader` (`Factor: 0.332`) für eine matte Metall-Klarlack-Optik gemischt (`[00:03:19]`). Eine `Normal Map` (*Object Space*, *OpenGL*, `Strength: 0.100`) speist `Metallic BSDF → Normal`.
- **Glas-Strang (unterer Eingang des äußeren `Mix Shader`):** Zwei `Glass BSDF`-Nodes (*Multiscatter GGX*, `Roughness: 0.112`, `IOR: 1.500`, violett und hellblau) werden über einen `Fresnel`-Node (`IOR: 1.700` → `Mix Shader → Factor`) gemischt (im frühen Stand in Screenshot 1 noch als einzelner Glas-Zweig zu sehen).
- **Übergang & Maske:** `Gabor Texture → Value` läuft über `Brightness/Contrast` (`Brightness: 0.000`, `Contrast: 4.000`) → obere `RGB Curves → Color` → `RGB to BW → Val` in den **`Factor`**-Eingang des äußeren `Mix Shader`, um Metall- und Glasstreifen sauber voneinander zu trennen (`[00:03:05]`).

![Überblick über den Glas- und Metall-Shader-Baum](screenshots/01_shader_glas_metall_ueberblick.jpg)

### Das Problem beim Displacement beheben (`[00:03:51]`–`[00:08:25]`)

1. `[00:04:09]` Im **Shader Editor** verbindet der `Mix`-Node (*Add → Color → Mix Color*, Typ *Color / Mix*) die Rillenform (aus der mittleren, invertierten `RGB Curves`) mit der feinen Oberflächen-Unruhe (`Noise Texture`), gesteuert über denselben Schwarz-Weiß-Faktor **`RGB to BW → Val`** an **`Mix → Factor`**.
2. `[00:04:57]`–`[00:07:49]` **Fehlverdrahtung im `Mix`-Node korrigieren:** Im fehlerhaften Ausgangszustand lag der gelbe `Color`-Ausgang der Noise-`RGB Curves` auf **`Mix → A`** (`Factor = 0`, also auf dem Glas!) und ein unnötiger `Invert Color`-Node hing zwischen `Mix → Result` und `Displacement → Height`.
   - **Exakte Klickfolge im Shader Editor:** Den `Invert Color`-Node per `Linksklick` markieren und mit **`X`** löschen (oder **`Strg + X`** für *Dissolve*, um die Leitung zu erhalten). Danach **`Mix → Result`** per `Linksklick + Ziehen` direkt mit **`Displacement → Height`** verbinden.
   - Anschließend die beiden Eingänge am `Mix`-Node tauschen: Die Leitung am Socket **`Mix → A`** per `Linksklick` greifen und auf **`Mix → B`** umstecken (oder alte Drähte per `Strg + Rechtsklick` durchtrennen). Nun **`Color`** der **mittleren, invertierten `RGB Curves`** (Rillenform) in **`Mix → A`** und **`Color`** der **unteren `RGB Curves`** (Noise-Strang) in **`Mix → B`** stecken (`[00:07:28]`–`[00:08:07]`).
   - *Sichtbares Ergebnis & Warum (`[00:08:25]`):* Im `Displacement`-Node (*Object Space*, `Midlevel: 0.500`; zum Testen `Scale` von `0.000` leicht erhöhen) bestimmt `Mix → A` den Bereich für `Factor = 0` und `Mix → B` den Bereich für `Factor = 1`. Nach dem Tausch bleiben die Glasstreifen glatt und nur noch die Metallstege werden verformt.

---

## 2. Displacement-Stärke bändigen: Clamp, Brightness/Contrast & RGB Curves (`[00:08:44]`)

Sobald `Displacement → Scale` im **Shader Editor** (`Material.006`) aktiv ist, schießt die ungefilterte `Noise Texture` zunächst viel zu extreme Zacken aus der Kugeloberfläche heraus (`[00:08:44]`, `[00:09:35]`):

1. `[00:08:57]` Im **Shader Editor** am `Mix`-Node (*Color / Mix*) die beiden Checkboxen **`Clamp Result`** und **`Clamp Factor`** per `Linksklick` aktivieren.
   - *Sichtbares Ergebnis:* Sowohl der Misch-Faktor als auch die Ergebniswerte bleiben strikt auf den Bereich `0.0` bis `1.0` begrenzt und reißen nicht mehr nach oben oder unten aus.
2. `[00:09:13]`–`[00:09:49]` Auf der Verbindungsleitung vom Noise-Zweig in Richtung `Mix` (hinter `Noise Texture → Factor` bzw. `Color`) mit `Shift + A → Color → Adjust → Brightness/Contrast` einen **`Brightness/Contrast`**-Node direkt auf die Leitung fallen lassen (`Linksklick`) und testweise `Brightness: -0.600` sowie `Contrast: -0.500` eintippen (`Linksklick` auf das Feld → Wert → `Enter`).
   - *Sichtbares Ergebnis:* Die extremen Nadelspitzen auf dem Metall werden abgefangen, allerdings verändert die grobe Helligkeitsverschiebung noch die Rillenkontur (`[00:09:29]`).

![Displacement mit Mix Clamp und Brightness/Contrast](screenshots/02_displacement_clamp_brightness_contrast.jpg)

3. `[00:10:52]`–`[00:15:30]` Zwischen `Brightness/Contrast → Color` und `Mix → B` eine **`RGB Curves`**-Node (`Shift + A → Color → RGB Curves`) schalten und im Kanal **`C`** (*Combined*) den Kontrast numerisch auf ein winziges Band herunterregeln (`[00:12:28]`):
   - Überflüssige Zwischenpunkte in der Kurve jeweils per `Linksklick` markieren und rechts neben den Koordinatenfeldern über das **`X`**-Symbol (*Delete Points*) löschen, bis nur noch linker und rechter Endpunkt übrig sind (`[00:12:39]`).
   - **Linker Endpunkt:** Im Kurvenfeld per `Linksklick` markieren, unten im **`X`**-Feld `0.0000` (`Enter`) und im **`Y`**-Feld **`0.500`** (`Enter`) eingeben (neutraler Mittelwert passend zu `Displacement → Midlevel: 0.500`).
   - **Rechter Endpunkt:** Im Kurvenfeld per `Linksklick` markieren, unten **`X = 1.0000`** belassen, auf das **`Y`**-Feld klicken, **`0.505`** eintippen und mit `Enter` bestätigen (`[00:15:26]`).
   - *Sichtbares Ergebnis:* Die Kurve wirkt fast waagerecht; der winzige Werteanstieg von nur `0.005` verhindert Plateaus und gibt dem Metall im **3D Viewport** (*Rendered*) genau die subtile, nicht-perfekte Mikro-Oberfläche (`[00:16:08]`).
4. `[00:15:43]`–`[00:17:45]` Im vorgeschalteten **`Brightness/Contrast`**-Node auf `Brightness: 0.600` und `Contrast: -0.500` (bzw. final `-0.300`, siehe Abschnitt 10) feinabstimmen. Danach alte, nicht mehr verbundene Rest-Nodes im Shader Editor (wie den verbliebenen `Diffuse BSDF` rechts unten) per `Linksklick` auswählen und mit **`X`** löschen (`[00:17:37]`).

![RGB Curves numerisch auf 0.505 eingestellt](screenshots/03_rgb_curves_feintuning_0505.jpg)

---

## 3. Volume Shader Grundlagen: Principled Volume an der Kugel (`[00:17:49]`)

Alle bisherigen Materialien (selbst *Subsurface Scattering*) steuern ausschließlich den **`Surface`**-Eingang des `Material Output` – also das Verhalten an der Grenzfläche (`[00:18:07]`–`[00:18:29]`). Um den gesamten **Innenraum** eines Objekts mit Nebel, Rauch oder Leuchtgas zu füllen, nutzt man im **Shader Editor** den **`Volume`**-Eingang (`[00:18:49]`):

1. `[00:19:34]` Im Workspace **Shading** (im **Shader Editor** von `Material.006`, Kugel `Cube` / `Cube.005`) mit **`Shift + A → Shader → Principled Volume`** den wichtigsten der vier Volume-Shader hinzufügen, oberhalb von `Material Output` per `Linksklick` absetzen und den grünen Ausgang **`Principled Volume → Volume`** per `Linksklick + Ziehen` mit **`Material Output → Volume`** verbinden (`[00:19:50]`).

![Principled Volume am Material Output der Kugel](screenshots/04_principled_volume_kugel_test.jpg)

2. `[00:21:26]` Zum Testen des reinen Volumens die grüne Leitung vom äußeren `Mix Shader → Shader` zu **`Material Output → Surface`** kappen (`Strg + Rechtsklick` quer über die grüne Leitung ziehen oder den Socket abziehen) und oben im **3D Viewport** im **Rendered**-Modus (`Z → Rendered`) beobachten.
   - *Sichtbares Ergebnis:* Die feste Glas-Metall-Hülle der Kugel verschwindet komplett und wird zu einer dreidimensionalen Nebelwolke in exakter Kugelform (`[00:21:30]`–`[00:21:49]`).
3. `[00:21:52]`–`[00:24:00]` Die zentralen Parameter direkt im **`Principled Volume`**-Node einstellen und im Viewport beobachten:
   - **Density** (z. B. `25.000` eintippen für extrem dichten Nebel): Bestimmt, wie dicht das Volumen ist und wie stark es sich selbst verschattet (`[00:21:57]`).
   - **Emission Strength** & **Emission Color**: Lässt das gesamte Volumen von innen heraus selbst leuchten (`[00:21:00]`, `[00:22:15]`).
   - **Color**: Grundfarbe des Streumediums (z. B. helles Türkis/Cyan über Klick auf das Farbfeld, `[00:23:09]`).
   - **Anisotropy** (`-1.0` bis `1.0`): Steuert, in welcher Richtung Licht im Nebel gestreut wird (`[00:23:52]`).
   - **Blackbody Intensity** & **Temperature**: Physikalische Temperaturstrahlung (Standard `1000 K`, `[00:22:43]`–`[00:23:05]`).

![Reines Kugel-Volumen ohne Surface-Shader](screenshots/05_volume_ohne_surface_nebel.jpg)

4. `[00:24:14]`–`[00:25:38]` **Erkenntnis & Aufräumen:** Verbindet man **`Mix Shader → Shader`** wieder mit **`Material Output → Surface`**, überdeckt der dichte Innen-Nebel zu viel von der klaren Glasbrechung. Daher im **Shader Editor** den `Principled Volume`-Node per `Linksklick` markieren und mit **`X`** wieder aus `Material.006` entfernen (`[00:25:35]`).

---

## 4. Alternative zum Kugel-Volumen: Point Light im Inneren (`[00:25:42]`)

Um das Innere der Glaskugel gezielt von innen türkis schimmern zu lassen, ohne das Glas milchig zu machen, platziert der Kurs stattdessen eine kleine Punktlichtquelle im Kugelzentrum (`[00:25:15]`):

1. `[00:25:52]` Im **3D Viewport** (oben im **Shading**- oder **Layout**-Workspace, Modus *Object Mode*) mit **`Shift + A → Light → Point`** ein neues Punktlicht (`Point.001` im Outliner) erzeugen.
2. `[00:27:04]`–`[00:28:33]` Das Licht exakt in die Mitte der Kugel setzen:
   - Im **Outliner** (oben rechts) per `Linksklick` **`Cube`** (`Cube.005`) auswählen und im **Properties Editor → Object Properties** (*oranges Quadrat-Icon*) oder im **N-Panel → Item → Transform** (`N` im 3D-Viewport) die Werte unter **`Location X / Y / Z`** nacheinander per `Strg + C` über dem jeweiligen Feld kopieren *(Hinweis: Ein direktes Parenting im Outliner per `Shift + Drag` behält bei verschobenem Mesh-Ursprung ggf. einen Offset bei, daher wird hier manuell ausgerichtet)*.
   - Im **Outliner** **`Point.001`** per `Linksklick` auswählen und die kopierten Werte jeweils mit `Strg + V` + `Enter` in **`Location X / Y / Z`** von `Point.001` einfügen.
3. `[00:29:57]`–`[00:32:32]` Mit ausgewähltem **`Point.001`** rechts im **Properties Editor** auf den Tab **Light** (*grünes Glühbirnen-Icon*) wechseln und die Parameter an die kleinen Szenenmaße (~`2 cm` Kugeldurchmesser) anpassen:
   - **Color:** Auf das Farbfeld klicken und einen kräftigen Türkis-/Cyan-Ton einstellen (`[00:29:58]`).
   - **Power:** Per `Linksklick` auf das Feld extrem klein auf **`0.005 W`** (`0.005` + `Enter`, `[00:30:33]`) setzen, da die Standardszene sehr klein modelliert ist und höhere Wattzahlen sonst alles überstrahlen (`[00:30:21]`).
   - **Radius:** Zum Testen eines sichtbaren Leuchtkerns auf `0.3 cm`–`0.4 cm` oder für einen punktgenauen Strahl final auf **`0 cm`** stellen; die Checkbox **`Soft Falloff`** bleibt aktiviert (`[00:30:42]`–`[00:32:26]`).
   - *Sichtbares Ergebnis:* Im **3D Viewport** (*Rendered*) bleibt das Glas außen kristallklar, während der Innenraum der Kugel gezielt türkis leuchtet.

![Türkisfarbenes Point Light im Inneren der Glaskugel](screenshots/06_point_light_im_inneren.jpg)

---

## 5. Szenen-Nebel & Lichtstrahlen mit Volume-Sphäre und Noise (`[00:32:40]`)

Wo `Principled Volume` wirklich glänzt, ist atmosphärischer Raumnebel um eine gesamte Szene herum (`[00:32:40]`):

1. `[00:32:59]`–`[00:34:07]` Im **3D Viewport** (*Object Mode*) mit **`Shift + A → Mesh → UV Sphere`** eine Kugel erzeugen, links unten im **Add UV Sphere**-Popup (oder per `F9`) den **`Radius`** auf **`25`** (bzw. so groß, dass die gesamte Szene inkl. Lichtern und Kamera darin liegt) einstellen und die Kugel im **Outliner** (oben rechts) per `Doppelklick` auf `Sphere` in **`Volume`** umbenennen.
2. `[00:34:13]`–`[00:34:35]` Bei ausgewähltem `Volume`-Objekt im **Properties Editor → Material Properties** (*rotes Kugel-Icon*) oder im Header des **Shader Editors** auf **`+ New`** klicken (`Material.007`). Im **Shader Editor** den standardmäßig erzeugten **`Principled BSDF`**-Node per `Linksklick` markieren und mit **`X`** **löschen**, sodass **`Material Output → Surface`** leer bleibt:
   - *Warum Surface löschen?* Die Hülle der riesigen Kugel muss unsichtbar bleiben, da sie sonst wie eine geschlossene graue Wand wirkt, Außenlicht blockiert und der Kamera die Sicht nimmt (`[00:34:26]`–`[00:34:42]`).
3. `[00:34:51]` Im **Shader Editor** mit **`Shift + A → Shader → Principled Volume`** den Volume-Shader hinzufügen und den grünen Ausgang **`Principled Volume → Volume`** mit **`Material Output → Volume`** verbinden (`[00:34:56]`).

![Große UV Sphere als Volume-Hülle um die Szene](screenshots/07_volume_sphaere_szene.jpg)

4. `[00:35:13]`–`[00:38:15]` Im **3D Viewport** (*Rendered*) entstehen sofort sichtbare **Lichtstrahlen (*God Rays*)** im Lichtkegel und volumetrische Schatten hinter Kegeln und Streben (`[00:36:30]`–`[00:36:58]`):
   - Über **`Density`** und **`Anisotropy`** im `Principled Volume`-Node dosierst du, wie stark die Strahlen sichtbar sind (`[00:37:13]`–`[00:37:23]`).
   - Mit **`Emission Strength`** lässt sich diffuser Tageslicht-Dunst simulieren (`[00:37:31]`–`[00:38:08]`).

![Volumetrische Lichtstrahlen und Schatten im Nebel](screenshots/08_volume_lichtstrahlen_schatten.jpg)

5. `[00:38:16]`–`[00:41:38]` **Ungleichmäßige Nebelschwaden statt grauer Suppe:**
   - Im **Shader Editor** (`Material.007`) mit **`Shift + A → Texture → Noise Texture`** (*3D*, *fBM*, `Normalize` ✓, `Scale: 21.900`, `Detail: 12.500`, `Roughness: 0.595`, `Lacunarity: 2.000`, `Distortion: 0.000`) und **`Shift + A → Color → Adjust → Brightness/Contrast`** (`Brightness: 1.700`, `Contrast: 4.000`) zwei Nodes anlegen.
   - Den grauen Ausgang **`Noise Texture → Factor`** in **`Brightness/Contrast → Color`** und **`Brightness/Contrast → Color`** in **`Principled Volume → Density`** ziehen (`[00:38:23]`–`[00:40:45]`).
   - *Sichtbares Ergebnis:* Die Dichte verteilt sich wolkenartig im Raum mit helleren Schwaden und dunkleren Schattenbereichen und verleiht dem Rendering deutlich mehr Tiefe und Charakter (`[00:39:30]`, `[00:41:24]`). *(Für die Kursabgabe ist das Volume optional, `[00:41:53]`.)*

![Noise Texture und Brightness/Contrast am Density-Eingang](screenshots/09_volume_noise_brightness_contrast.jpg)

---

## 6. Testwürfel, UV-Map verstehen & neue Bildtextur anlegen (`[00:42:53]`)

Um gezielt Logos, Schriftzüge oder handgemalte Abnutzungsspuren auf ein 3D-Objekt zu bringen, braucht Blender eine **UV-Map** (`[00:43:00]`–`[00:43:18]`):

1. `[00:43:36]`–`[00:45:41]` Testwürfel **`Cube.002`** im **3D Viewport** (*Object Mode*) vorbereiten:
   - **`Shift + A → Mesh → Cube`** drücken und sofort unten links im **Add Cube**-Popup (*Adjust Last Operation* / `F9`) **`Size`** auf **`4 cm`** stellen *(damit `Scale` im Transform auf `1.000` bleibt und Bevels sauber arbeiten)*. Mit `G` / `R` frei im Hintergrund platzieren.
   - Rechts im **Properties Editor → Modifiers** (*blauer Schraubenschlüssel*) über **`Add Modifier → Generate → Bevel`** einen Bevel-Modifier hinzufügen: Modus **`Edges`**, **`Width Type: Offset`**, **`Amount: 0.5 cm`**, **`Segments: 5`**, **`Limit Method: Angle`** (`Angle: 30°`).
   - Im **3D Viewport** auf `Cube.002` **`Rechtsklick → Shade Auto Smooth`** anwenden (`[00:44:54]`).
   - Im **Properties Editor → Material Properties** (*rotes Kugel-Icon*) auf **`+ New`** klicken (`Material.008`) und am `Principled BSDF` **`Metallic: 0.000`** sowie **`Roughness: 0.166`** setzen (`[00:45:29]`–`[00:45:41]`).

![4-cm-Testwürfel mit Bevel-Modifier](screenshots/10_testwuerfel_bevel_autosmooth.jpg)

2. `[00:46:35]` Oben in der Workspace-Leiste per `Linksklick` auf **`UV Editing`** wechseln (mit ausgewähltem `Cube.002`):
   - Links öffnet sich der **UV Editor** (2D-Fläche), rechts der **3D Viewport** im **Edit Mode**.
   - Eine **UV-Map** faltet die 3D-Oberfläche wie einen Bastelbogen in 2D auf, sodass jeder Punkt auf dem Objekt eine eindeutige `(U, V)`-Bildkoordinate bekommt (`[00:46:57]`–`[00:47:35]`). Grundobjekte wie der Würfel bringen dieses T-förmige UV-Kreuz bereits kostenlos mit (`[00:46:45]`).
   - Klickst du rechts im *Face Select* (`3`) per `Linksklick` eine einzelne Würfelfläche an, siehst du links im UV Editor sofort das zugehörige Quadrat markiert (`[00:48:07]`–`[00:48:21]`).

![UV-Editing-Workspace mit Standard-UV-Map des Würfels](screenshots/11_uv_editing_wuerfel_uv_map.jpg)

3. `[00:48:33]`–`[00:50:40]` Im **UV Editor** (links) im oberen Header auf **`Image → New`** klicken, im Dialog **`Name: image-texture`**, **`Width: 1024 px`**, **`Height: 1024 px`**, **`Alpha`** ✓ eintragen und mit **`OK`** bestätigen. Danach im selben Header zwingend auf **`Image → Save As`** (oder `Umschalt + Alt + S`) klicken, Zielordner wählen, Dateiname **`image-texture.png`** (Dateiformat *PNG*) bestätigen und auf **`Save As Image`** klicken (`[00:50:01]`–`[00:50:37]`).
   - *Sichtbares Ergebnis & Warum (`[00:50:40]`–`[00:50:53]`):* Hinter der Würfel-UV-Map liegt nun eine echte, auf der Festplatte gespeicherte `1024×1024`-schwarze PNG-Datei, die Blender (oder externe Programme wie GIMP/Photoshop) sicher verwalten und bemalen kann.

![Neue 1024x1024-Bildtextur als PNG gespeichert](screenshots/12_image_new_save_as.jpg)

---

## 7. Texture Paint & Shading verbinden (Base Color) (`[00:51:06]`)

1. `[00:49:25]`–`[00:51:36]` Oben in der Workspace-Leiste auf **`Texture Paint`** wechseln:
   - Im Header des linken **Image Editors** (*Paint*-Modus) über das Bild-Dropdown die Textur **`image-texture`** auswählen.
   - Im Pinsel-Dropdown oben links (oder rechts in den **Tool Settings → Brush Settings**) den Pinsel **`Paint Hard`** auswählen, **`Blend: Mix`**, **`Size: 5 px`**, **`Strength: 1.000`** und im **Color Picker** reines Weiß einstellen.
   - Mit gedrücktem `Linksklick` im linken 2D-Image-Editor direkt auf die schwarze Fläche malen (`[00:51:16]`–`[00:51:25]`). *(Auf dem 3D-Würfel rechts erscheint zu diesem Zeitpunkt noch nichts, weil die Textur noch nicht im Material verdrahtet ist.)*

![Erster Pinselstrich im Texture-Paint-Workspace](screenshots/13_texture_paint_erster_strich.jpg)

2. `[00:51:39]`–`[00:53:46]` Oben in der Workspace-Leiste auf **`Shading`** wechseln (`Cube.002` ausgewählt) und im **Shader Editor** das Material **`Material.008`** ergänzen:
   - **`Shift + A → Input → Texture Coordinate`** hinzufügen und den blauen Ausgang **`UV`** in **`Image Texture → Vector`** stecken (`[00:53:14]`).
   - Optional dazwischen: **`Shift + A → Vector → Mapping`** (`Type: Point`, `Texture Coordinate → UV` → `Mapping → Vector` → `Image Texture → Vector`), falls die Position noch verschoben werden soll (`[00:53:34]`).
   - **`Shift + A → Texture → Image Texture`** hinzufügen und im Dropdown **`image-texture`** laden (`Linear`, `Flat`, `Repeat`, `Single Image`, `Color Space: sRGB`, `Alpha: Straight`, `[00:52:54]`). *(Hinweis: Solange kein Bild gewählt ist, leuchtet der Würfel im Viewport knallpink als Warnsignal für eine fehlende Textur, `[00:52:38]`.)*
   - Den gelben Ausgang **`image-texture → Color`** mit **`Principled BSDF → Base Color`** verbinden (`[00:52:33]`).
3. `[00:53:54]`–`[00:54:59]` Im Header des **Image Editors** (im Workspace **Texture Paint**) über **`Image → Save`** (`Alt + S`) speichern, sobald dort `*Image` als Hinweis auf ungespeicherte Pixel steht. Danach siehst du die weißen Pinselstriche im **3D Viewport** live auf dem schwarzen Würfel und kannst sowohl rechts direkt in **3D** als auch links auf der **2D**-UV-Fläche mit `Linksklick` auf den Würfel malen (`[00:54:21]`).

![Texture Coordinate UV und Image Texture im Shader Editor](screenshots/14_shading_image_texture_uv.jpg)

---

## 8. Praxis-Anwendungen: Abnutzung über Roughness & variables Glas über IOR (`[00:55:29]`)

Eine selbst gemalte Graustufen-Textur muss nicht nur für Farben herhalten – viel realistischer wirkt sie zur Steuerung von Oberflächeneigenschaften (`[00:55:41]`):

### 1. Stumpfe, abgenutzte Kanten über `Roughness` (`[00:55:41]`–`[00:58:50]`)

1. `[00:56:07]`–`[00:56:48]` Im Workspace **`Texture Paint`** (zuvor alte Teststriche ggf. mit `Strg + Z` entfernen oder schwarz übermalen) im Pinsel-Dropdown oben links (oder in der unteren Brush-Asset-Leiste) auf den weichen Pinsel **`Airbrush`** umschalten, Farbe Weiß und eine größere Pinselspitze (z. B. `Size: 52 px`, für zarte Schlieren `Strength` niedrig regeln) wählen. Anschließend mit `Linksklick` sowohl rechts im **3D Viewport** direkt über die Bevel-Kanten von `Cube.002` als auch links im **2D-Image-Editor** entlang der weißen UV-Kantenlinien feine weiße/graue Schlieren aufmalen (`[00:56:36]`).

![Airbrush-Kantenabnutzung im 3D-Viewport malen](screenshots/15_texture_paint_3d_airbrush.jpg)

2. `[00:57:04]`–`[00:58:34]` In den Workspace **`Shading`** wechseln (`Cube.002`, `Material.008` im **Shader Editor**):
   - Die Leitung von **`image-texture → Color`** von `Principled BSDF → Base Color` lösen (am Socket `Base Color` per `Linksklick` abziehen) und stattdessen in **`Principled BSDF → Roughness`** stecken (`[00:57:14]`).
   - Am `Principled BSDF` für Metall **`Base Color`** auf ein neutrales Hellgrau/Weiß und **`Metallic`** auf **`1.000`** stellen (`Texture Coordinate → UV` bleibt in `image-texture → Vector`).
   - *Sichtbares Ergebnis:* Überall wo die Textur schwarz (`0.0`) ist, spiegelt das Metall spiegelblank; entlang der mit Airbrush weiß/grau bemalten Kanten (`> 0.0`) entstehen exakt platzierte matte, abgeschliffene Gebrauchsspuren (`[00:57:49]`–`[00:58:01]`). *(Änderungen am Bild ggf. im Texture-Paint-Header mit `Image → Save` sichern.)*

![Image Texture am Roughness-Eingang für Metall-Abnutzung](screenshots/16_image_texture_roughness_metall.jpg)

### 2. Variable Lichtbrechung über `IOR` (`[00:58:50]`–`[01:00:27]`)

1. `[00:58:50]`–`[00:59:53]` Im **Shader Editor** (`Shading`-Workspace, `Material.008`) am **`Principled BSDF`**:
   - **`Metallic`** zurück auf **`0.000`** und **`Roughness`** niedrig auf **`0.087`** stellen (bei Bedarf *Transmission Weight* für transparentes Glas erhöhen).
   - Die Leitung **`image-texture → Color`** vom Socket `Roughness` lösen und in **`Principled BSDF → IOR`** einstecken (`[00:59:32]`–`[00:59:53]`).
   - *Sichtbares Ergebnis & Hinweis (`[00:59:18]`, `[01:00:14]`):* Der Brechungsindex ändert sich lokal entlang der gemalten Maske. Da reines Schwarz (`0.0`) einem unrealistischen IOR von `0` entspricht, sollte man in finalen Projekten per `Map Range`- oder `Math`-Node die `0.0–1.0`-Werte auf reale Glas-IORs (z. B. `1.30` bis `1.60`) abbilden.
2. `[01:00:39]`–`[01:03:44]` *Fazit zu UV-Maps:* Bei einfachen Objekten wie Würfeln ist UV-Painting schnell erledigt und hervorragend geeignet, um Modelle für die Abgabe glaubwürdiger und gebraucht aussehen zu lassen (`[01:03:21]`). Komplexe organische Meshes mit Hunderttausenden Faces sauber zu *unwrappen* ist dagegen ein eigenes, anspruchsvolles Feld (`[01:02:00]`–`[01:03:05]`).

![Image Texture am IOR-Eingang für variables Glas](screenshots/17_image_texture_ior_glas.jpg)

---

## 9. Node Arrange Add-on & Ausblick auf Licht, Rendering und Abgabe (`[01:05:06]`)

1. `[01:05:32]`–`[01:07:36]` Auf Tipp aus der Runde testet der Dozent im Workspace **Shading** (Objekt `Cube` / `Cube.005`, `Material.006`) im **Shader Editor** das Add-on **Node Arrange**:
   - Alle Nodes im Baum mit **`A`** (*Select All*) markieren und ggf. zugeklappte `RGB Curves`-Nodes vorher aufklappen, damit die Kurven lesbar bleiben (`[01:06:39]`).
   - Mit der Taste **`N`** rechts im Shader Editor das **N-Panel** öffnen, ganz rechts auf den Reiter **`Arrange`** klicken, im Abschnitt **`Arrange`** die Auswahl auf **`Nodes`** belassen und per `Linksklick` auf **`Arrange Selected Nodes`** drücken (`[01:05:54]`; darunter bietet `Recenter` zusätzlich `Recenter Selected Nodes`).
   - *Sichtbares Ergebnis:* Alle Nodes von `Material.006` werden automatisch inklusive sauberer Abzweigungen und Reroute-Punkte von links nach rechts sortiert, sodass der gesamte Baum übersichtlich dokumentiert werden kann (`[01:06:12]`–`[01:06:46]`).

![Mit Node Arrange sortierter Glas-Metall-Shader-Baum](screenshots/18_node_arrange_kompletter_baum.jpg)

2. `[01:08:38]`–`[01:11:29]` **Ausblick & Organisatorisches:**
   - Nächste Woche (vor bzw. um die Projektwoche) folgen **Lichtsetzung (Lighting)**, **Rendering** und **Kameras**, um die Szene final in Szene zu setzen (`[01:08:48]`–`[01:09:14]`).
   - Auf Rückfrage zur Abgabe erklärt der Dozent, dass eine reine Textliste auf Ilias komplexe prozedurale Shader nicht vollständig abbilden kann – die gezeigten Konzepte (*Materialien, Displacement, UV/Image Texture am Würfel*) dienen als praxisnahe Basis für das eigene Abgabeprojekt (`[01:09:35]`–`[01:10:56]`).

---

## 10. Vollständiger Node-Tree (Referenz)

Die vier hochauflösenden Einzelansichten zeigen den final mit **Node Arrange** sortierten Shader-Baum von **`Material.006`** (Objekt `Cube` / Mesh `Cube.005`, Workspace **Shading → Shader Editor**) mit allen exakten Endwerten und Socket-Verbindungen zum Nachbauen:

1. **Links/Oben – `Gabor Texture`, `RGB Curves` & `Displacement`:**  
   `Gabor Texture` (`3D`, `Scale: 3.500`, `Frequency: 3.800`, `Anisotropy: 0.524`): **`Value`** → `Brightness/Contrast → Color` (`Brightness: 0.000`, `Contrast: 4.000`). Dessen **`Color`** verzweigt in:
   - **Obere `RGB Curves`** (`(0.7394, 0.8674)`, `Factor: 1.000`) → **`Color`** in `RGB to BW → Color` → **`Val`** per Reroute in **`äußerer Mix Shader → Factor`** UND direkt in **`Mix → Factor`**.
   - **Mittlere invertierte `RGB Curves`** (`(0.2421, 0.8257)`, `Factor: 1.000`) → **`Color`** in **`Mix → A`**.
   - Die **untere `RGB Curves`** (Noise-Strang) speist **`Mix → B`**.  
   `Mix` (`Color`, Modus `Mix`, **`Clamp Result`** ✓, **`Clamp Factor`** ✓): **`Result`** → **`Displacement → Height`** (`Object Space`, `Midlevel: 0.500`, `Scale: 0.000` im Ruhestand / für Effekt > `0` setzen) → **`Displacement`** in **`Material Output → Displacement`**.

![Shader-Referenz 1: Gabor Texture, RGB Curves, Mix und Displacement](screenshots/ref_shader_01_gabor_curves_displacement.png)

2. **Mitte – `Noise Texture`, `Normal Map`, Patina & `Mix Shader`:**  
   `Noise Texture` (`3D`, `Multifractal`, `Scale: 23.300`, `Detail: 10.200`, `Roughness: 1.000`, `Lacunarity: 2.900`, `Distortion: 0.000`): Ausgang **`Factor`** speist drei Wege:
   - **`Normal Map → Color`** (`Object Space`, `OpenGL`, `Strength: 0.100`) → **`Normal`** in `Metallic BSDF → Normal` (`Multiscatter GGX`, `F82 Tint`, `Roughness: 0.295`, `Anisotropy: 0.000`, `Rotation: 0.000`) → **`BSDF`** in den **oberen `Shader`-Eingang** des **inneren `Mix Shader`** (`Factor: 0.332`).
   - Über einen Reroute in **`Brightness/Contrast → Color`** (`Brightness: 0.600`, `Contrast: -0.300`) → **`Color`** in die feine **`RGB Curves`** (`Factor: 1.000`, Endpunkt `(1.0000, 0.5050)`) → **`Color`** in **`Mix → B`** (für Mikro-Displacement).
   - Direkt in **`Multiply → Value`** (Math `Multiply`, zweiter Wert `-1.000`, `Clamp` aus) → **`Value`** in **`Add → Value`** (Math `Add`, zweiter Wert `0.500`, `Clamp` aus) → **`Value`** in **`Glossy BSDF → Roughness`** (`Multiscatter GGX`, hellgrüne Patina-Farbe).

![Shader-Referenz 2: Noise Texture, Normal Map, Patina und Mix Shader](screenshots/ref_shader_02_noise_normal_patina_mix.png)

3. **Unten/Rechts – Patina-Verzweigung & Übergang zum Glas-Zweig:**  
   **`Glossy BSDF → BSDF`** geht in den **unteren `Shader`-Eingang** des **inneren `Mix Shader`** (`Factor: 0.332`). Dessen **`Shader`**-Ausgang speist den **oberen `Shader`-Eingang** des **äußeren `Mix Shader`**, während der untere Glas-`Mix Shader` in den **unteren `Shader`-Eingang** des **äußeren `Mix Shader`** führt und **`äußerer Mix Shader → Shader`** in **`Material Output → Surface`** endet.

![Shader-Referenz 3: Patina Glossy BSDF und Verzweigung zum Fresnel-Glas](screenshots/ref_shader_03_patina_glossy_und_fresnel.png)

4. **Unten – `Fresnel` & Dual-`Glass BSDF`:**  
   `Fresnel` (`IOR: 1.700`): **`Factor`** → **`Glas-Mix Shader → Factor`**. Der **obere `Glass BSDF`** (violett, `Multiscatter GGX`, `Roughness: 0.112`, `IOR: 1.500`) geht per **`BSDF`** in den **oberen `Shader`-Eingang** des Glas-`Mix Shader`, der **untere `Glass BSDF`** (hellblau, `Multiscatter GGX`, `Roughness: 0.112`, `IOR: 1.500`) in dessen **unteren `Shader`-Eingang**. Der Ausgang **`Shader`** führt nach oben in den **unteren `Shader`-Eingang** des äußeren `Mix Shader`.

![Shader-Referenz 4: Fresnel und beide Glass BSDFs](screenshots/ref_shader_04_fresnel_dual_glass.png)

---

## 11. Shortcut- & Parameter-Cheat-Sheet

| Bereich / Befehl | Funktion & wichtige Werte |
| :--- | :--- |
| **`Mix` (Color) → `Clamp Result` / `Clamp Factor`** | Begrenzt Werte auf `0.0–1.0`, verhindert extreme Ausreißer beim *Displacement* |
| **`RGB Curves`** (für feines *Displacement*) | Endpunkte numerisch auf `(0.0, 0.500)` und `(1.0, 0.505)` für subtile Mikro-Unebenheiten |
| **`Principled Volume`** (`Material Output → Volume`) | Füllt das Volumen eines Objekts (*Density*, *Color*, *Emission Strength*, *Anisotropy*); bei Szenen-Nebel *Surface*-Shader löschen! |
| **`Light → Point`** (in kleiner Szene) | Extrem geringe `Power` (z. B. `0.005 W`) und kleiner `Radius` (`0.0–0.4 cm`) für inneres Glühen einer `2-cm`-Kugel |
| **`UV Editing` → `Image → New` + `Save As`** | Neue `1024×1024`-Textur erstellen und zwingend als `.png` speichern, bevor gemalt wird |
| **`Texture Paint`** (`Paint Hard` / `Airbrush`) | Direkt im 2D-Image-Editor oder in 3D auf das Objekt malen; danach Bild speichern (`*Image → Save`) |
| **`Texture Coordinate (UV)` → `Image Texture`** | Verbindet gemalte Map mit `Base Color`, `Roughness` (Abnutzung) oder `IOR` (Brechung); pinkes Mesh = Bild nicht zugewiesen |
| **N-Panel → `Arrange` (`Node Arrange`)** | `Arrange Selected Nodes` richtet komplexe Shader-Bäume automatisch übersichtlich aus |

### Wichtige Node- & Modifier-Werte aus Teil 6b

| Element | Verwendete Einstellungen |
| :--- | :--- |
| **`Material.006` (Kugel-Shader)** | `Glass BSDF` (*Multiscatter GGX*, `Roughness: 0.112`, `IOR: 1.500`) gemischt mit `Metallic BSDF` (`Roughness: 0.295`) + `Glossy BSDF` (`Mix Factor: 0.332`); `Normal Map` (*Object Space*, `Strength: 0.100`); `Displacement` (*Object Space*, `Midlevel: 0.500`) |
| **`Material.007` (Szenen-Nebel `Volume`)** | Kein `Surface`-Shader; `Principled Volume` gespeist von `Noise Texture` (`Scale: 21.900`, `Detail: 12.500`, `Roughness: 0.595`) → `Brightness/Contrast` (`Brightness: 1.700`, `Contrast: 4.000`) → `Density` |
| **`Cube.002` (UV-Testwürfel)** | Kantenlänge `4 cm`, `Bevel` (`Offset`, `Amount: 0.5 cm`, `Segments: 5`, `Angle: 30°`) + `Auto Smooth`; `Material.008` mit `image-texture.png` (`1024×1024`) |

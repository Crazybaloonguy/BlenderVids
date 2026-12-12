# Blender 5.2 – Teil 6a: Shader-Displacement korrigieren, Gabor-Masken verfeinern, Normal Maps & Patina

- **Quelle:** `D:\BlenderVids\Video_2026-11-10_15-46-53.mp4`
- **Videodauer:** `01:48:12` (Vorlauf ohne Ton bis `[00:17:12]`; Pause ab `[01:27:32]` bis Videoende)
- **Erkannte Software-Version:** **Blender 5.2.0 LTS** (Fortsetzung von `uebung-001.blend`, Objekt `Cube` / `Cube.005`, Material `Material.006`)
- **Ziel des Teils:** Das seitlich verzogene *Vector Displacement* durch den korrekten **Displacement**-Node ersetzen, harte Kanten der *Gabor Texture* mit *RGB Curves* und `Diffuse BSDF`-Debugging entschärfen, feine Metall-Mikrostrukturen über eine **Normal Map** (`Noise Texture`) ergänzen sowie einen gebrauchten **Patina-/Grünspan-Effekt** und eine maskierte Multi-Layer-Displacement-Map aufbauen.

> [!NOTE]
> **Einordnung im Kurs:** Von `[00:00:00]` bis `[00:17:12]` läuft stummer Vorlauf vor Vorlesungsbeginn. Von `[00:17:12]` bis `[00:19:04]` folgen Mikrofon-Check, Probleme mit der Tasten-Anzeige und eine kurze organisatorische Frage zum Nachholen verpasster Material-Übungen (Empfehlung: Kommilitonen fragen und Blender Manual nutzen). Der fachliche Teil läuft von `[00:19:10]` bis `[01:27:32]`, bevor der Kurs in die Pause geht (`[01:27:32]`–`[01:48:12]`, Fortsetzung in Teil 6b).

---

## Inhaltsverzeichnis

1. [Ausgangsstand & Displacement-Fix: „Displacement“ statt „Vector Displacement“ (`[00:19:10]`)](#1-ausgangsstand--displacement-fix-displacement-statt-vector-displacement-001910)
2. [Shader-Aufbau aufräumen & Fresnel-Test beim Glossy-Zweig (`[00:22:09]`)](#2-shader-aufbau-aufräumen--fresnel-test-beim-glossy-zweig-002209)
3. [Ausgefranste Kanten analysieren & mit „RGB Curves“ glätten (`[00:26:35]`)](#3-ausgefranste-kanten-analysieren--mit-rgb-curves-glätten-002635)
4. [Debug-Workflow im Shader Editor: „Diffuse BSDF“ als Vorschau (`[00:31:55]`)](#4-debug-workflow-im-shader-editor-diffuse-bsdf-als-vorschau-003155)
5. [Displacement nur aufs Metall maskieren & „Gabor Value“ entdecken (`[00:34:15]`)](#5-displacement-nur-aufs-metall-maskieren--gabor-value-entdecken-003415)
6. [Normal Maps verstehen: „Wave Texture“ vs. „Noise Texture (Multifractal)“ (`[00:59:46]`)](#6-normal-maps-verstehen-wave-texture-vs-noise-texture-multifractal-005946)
7. [Angelaufene Metall-Patina über „Roughness“ & Math-Nodes (`[01:14:47]`)](#7-angelaufene-metall-patina-über-roughness--math-nodes-011447)
8. [Mikro-Struktur per „Mix Color (Multiply)“ ins Metall-Displacement mischen (`[01:17:49]`)](#8-mikro-struktur-per-mix-color-multiply-ins-metall-displacement-mischen-011749)
9. [Vollständiger Node-Tree (Referenz)](#9-vollständiger-node-tree-referenz)
10. [Shortcut- & Parameter-Cheat-Sheet](#10-shortcut---parameter-cheat-sheet)

---

## 1. Ausgangsstand & Displacement-Fix: „Displacement“ statt „Vector Displacement“ (`[00:19:10]`)

Im Ausgangsstand (`uebung-001.blend`) liegt im **3D-Viewport** (Shading: `Z` → **Rendered**) auf dem Objekt `Cube` (Mesh `Cube.005`, rechts im **Properties → Modifiers**-Tab mit `Subdivision` Level `8`, `Cast → Sphere`, `Smooth by Angle 30°`) bereits das kombinierte Glas-/Metall-Material `Material.006`. Im **Shader Editor** (unten, Modus **Object**, Slot 1: `Material.006`) ist jedoch noch ein *Vector Displacement*-Node aktiv, wodurch die Verformung seitlich gekippt wirkt (`[00:19:10]`–`[00:20:07]`).

![Ausgangsstand aus dem vorherigen Teil im Shader Editor und 3D-Viewport](screenshots/01_ausgangsstand_shader_und_objekt.jpg)

### Ursache und Korrektur (`[00:19:47]`–`[00:21:05]`)

1. `[00:19:50]` **Modus / Ort:** Unten im **Shader Editor** (Modus **Object**, Material `Material.006`).  
   **Aktion:** Den bisherigen **Vector Displacement**-Node per `Linksklick` auswählen und mit `X` (oder `Entf`) löschen. Danach `Shift + A` → **Vector → Displacement** wählen und den neuen **Displacement**-Node per `Linksklick` rechts vor dem `Material Output` absetzen.  
   **Warum:** *Vector Displacement* interpretiert Grau-/Farbwerte als gerichteten 3D-XYZ-Vektor und kippt das Relief zur Seite; der normale *Displacement*-Node arbeitet entlang der Flächennormalen.
2. `[00:20:36]` **Verbindungen & Werte:** Im **Displacement**-Node im ersten Dropdown **`Object Space`** belassen, auf **`Midlevel`** klicken und `0.500` + `Enter` eingeben, auf **`Scale`** klicken und `0.0003` + `Enter` eingeben (wird im UI auf 3 Nachkommastellen als `0.000` gerundet angezeigt). Danach per `Linksklick + Ziehen` verbinden:
   - **RGB Curves (`Color`)** → **Invert Color (`Color`)** (`Factor = 1.000`)
   - **Invert Color (`Color`)** → **Displacement (`Height`)**
   - **Displacement (`Displacement`)** → **Material Output (`Displacement`)** (`[00:20:55]`).  
   - **Erwartetes Ergebnis (`[00:21:00]`):** Im **3D-Viewport** steht das Metall-/Glas-Relief auf der Kugel nun zentriert und wölbt sich gleichmäßig entlang der jeweiligen **Flächennormalen** nach außen/innen statt zu einer Seite zu kippen.

![Korrekter Displacement-Node statt Vector Displacement mit Scale-Einstellung](screenshots/02_displacement_node_korrektur.jpg)

---

## 2. Shader-Aufbau aufräumen & Fresnel-Test beim Glossy-Zweig (`[00:22:09]`)

Im **Shader Editor** (`Material.006`) zunächst alle unverbundenen Test-Nodes entfernen (`[00:22:09]`–`[00:22:45]`): den losen **Diffuse BSDF** oben sowie den unteren unverbundenen Teststrang (`Brightness/Contrast` → `RGB Curves` → `Multiply`) per `Linksklick` (oder Rahmenauswahl mit `B` + Ziehen) markieren und mit `X` löschen. Danach besteht der Shader aus drei klaren Zweigen (`[00:22:51]`–`[00:24:36]`):

![Aufgeräumter Shader-Aufbau: Glas-Zweig mit Fresnel, Gabor-Maske und Metall-Zweig](screenshots/03_shader_aufbau_ueberblick.jpg)

- **Glas-Zweig (oben):** Zwei **Glass BSDF**-Nodes (oben lila, unten hellblau) sind mit dem oberen bzw. unteren `Shader`-Eingang eines **Mix Shader**-Nodes verbunden (`Glass BSDF (BSDF)` → `Mix Shader (Shader)`). Ein **Fresnel**-Node (`IOR = 1.500`) steuert über **`Fresnel (Factor)` → `Mix Shader (Factor)`** das Mischverhältnis, und **`Mix Shader (Shader)`** geht in den oberen `Shader`-Eingang des äußeren (Haupt-) **Mix Shader** – dadurch schimmert das Glas im Zentrum lila und zu den Rändern hin bläulich (`[00:22:51]`–`[00:23:13]`).
- **Trenn-Maske (links):** Eine **Gabor Texture** (`3D`, `Scale = 4.400`, `Frequency = 2.200`, `Anisotropy = 0.519`) führt über **`Gabor Texture (Phase)` → `Brightness/Contrast (Color)`** (`Brightness = -0.300`, `Contrast = 3.100`) → **`Brightness/Contrast (Color)` → `RGB Curves (Color)`** → **`RGB Curves (Color)` → `RGB to BW (Color)`** und liefert über **`RGB to BW (Val)` → äußerer `Mix Shader (Factor)`** den harten Schwarz-Weiß-Faktor zwischen Glas und Metall (`[00:23:21]`–`[00:23:55]`).
- **Metall-Zweig (unten):** Ein mattes **Metallic BSDF** (`Multiscatter GGX`, `F82 Tint`, gelbgoldener `Base Color`/`Edge Tint`, `Roughness = 0.295`) geht über **`Metallic BSDF (BSDF)`** in den oberen `Shader`-Eingang eines inneren **Mix Shader** (`Factor = 0.332`); ein glänzender grüner **Glossy BSDF** (`Multiscatter GGX`, `Roughness = 0.062`) geht über **`Glossy BSDF (BSDF)`** in den unteren `Shader`-Eingang. Dessen Ausgang **`Mix Shader (Shader)`** führt in den unteren `Shader`-Eingang des äußeren **Mix Shader** → `Material Output (Surface)` (`[00:23:55]`–`[00:24:36]`).

> [!TIP]
> **Kurztest mit Fresnel (`[00:24:36]`–`[00:26:31]`):** Im **Shader Editor** probeweise `Fresnel (Factor)` (sowie davor testweise ein `Invert Color` bzw. `Math → Multiply` mit `-1.000`) in den **`Factor`**-Eingang des inneren Metall-/Glossy-**Mix Shader** ziehen. Da der Glanz dadurch nur am Rand statt auf den Frontflächen landet und eine Invertierung über `Invert Color` / `-1` an dieser Stelle nicht greift, die Leitung mit `Strg + Rechtsklick + Ziehen` wieder durchtrennen und `Factor` per `Linksklick` wieder fest auf **`0.332`** + `Enter` setzen.

---

## 3. Ausgefranste Kanten analysieren & mit „RGB Curves“ glätten (`[00:26:35]`)

Bei genauerer Betrachtung im **3D-Viewport** (*Rendered*) zeigen sich am Übergang zwischen Metall und Glas deutliche Treppenstufen/Zacken – obwohl rechts in **Properties → Modifiers** im **Subdivision**-Modifier (*Catmull-Clark*) bereits **`Levels Viewport = 8`** eingestellt ist (`6` war noch gröber, `[00:26:51]`–`[00:27:19]`).

![Nahaufnahme der ausgefransten Kanten trotz Subdivision Surface Level 8](screenshots/04_kantenartefakte_und_subd_8.jpg)

### Fehlerquelle eingrenzen & Kontrast entschärfen (`[00:27:20]`–`[00:31:40]`)

1. `[00:27:50]` **Nodes per Mute testen:** Im **Shader Editor** nacheinander auf **Brightness/Contrast** und **RGB Curves** per `Linksklick` klicken und **`M`** (*Mute*) drücken, um sie temporär stummzuschalten (Node wird halbtransparent, Signal läuft unverändert durch) und mit erneutem **`M`** wieder zu aktivieren (`[00:27:58]`). So zeigt sich, dass vor allem die extreme Kurve im **RGB Curves**-Node die harten Stufen verstärkt.
2. `[00:28:17]` **RGB Curves abflachen & abrunden:** Im **RGB Curves**-Node (Kanal `C`) den aktiven oberen Kurvenpunkt per `Linksklick + Ziehen` aus der extremen Ecke oben links nach rechts/unten ziehen (im Screenshot auf ca. `X = 0.3368`, `Y = 0.7234` in den beiden Koordinatenfeldern unter dem Kurvenfeld sichtbar). Zusätzlich unten links unter dem Kurvenfeld sicherstellen, dass als Handle-Typ **`Auto Handle`** (linkes Kurven-Icon mit Punkt, nicht das spitze Winkel-Icon `Vector Handle`) aktiv ist, damit die Kurve weich abgerundet verläuft (`[00:28:58]`).
   - **Erwartetes Ergebnis (`[00:31:17]`–`[00:31:38]`):** Im **3D-Viewport** werden die gezackten Metallkanten deutlich glatter; gleichzeitig läuft am Übergang eine leichte Farb-/Reflexionsverzerrung ins Glas über, sodass die Glasflächen optisch leicht in das Metall eingelassen wirken.
3. `[00:30:00]`–`[00:30:32]` **Gegenprobe in der Gabor Texture:** Ein Test an `Anisotropy`, `Frequency` und `Scale` in der **Gabor Texture** ändert nur die Streifenform, beseitigt aber die Zacken bei zu hartem Kontrast nicht.

![Abgerundete RGB Curves reduzieren den harten Kantenkontrast](screenshots/05_rgb_curves_weichere_kanten.jpg)

---

## 4. Debug-Workflow im Shader Editor: „Diffuse BSDF“ als Vorschau (`[00:31:55]`)

Da es im **Shader Editor** (anders als in *Geometry Nodes*) keine eingebaute *Viewer Node* gibt (`[01:01:47]`), nutzt der Kurs einen einfachen Vorschau-Trick zur Masken-Kontrolle:

1. `[00:31:55]` **Vorschau-Shader anlegen:** Im **Shader Editor** `Shift + A` → **Shader → Diffuse BSDF** wählen und den Node rechts neben den Masken-Nodes absetzen (`Roughness = 0.000` oder Standard). Dann per `Linksklick + Ziehen` **`Diffuse BSDF (BSDF)` → `Material Output (Surface)`** verbinden (ersetzt temporär den Haupt-`Mix Shader`).
2. `[00:32:32]` **Ausgänge einzeln prüfen:** Per `Linksklick + Ziehen` nacheinander **`Gabor Texture (Value)`**, **`Gabor Texture (Intensity)`** und **`Gabor Texture (Phase)`** sowie Zwischen-Outputs (z. B. `RGB Curves (Color)`) in **`Diffuse BSDF (Color)`** stecken (`[00:32:32]`–`[00:33:18]`).
   - **Wichtig (`[00:33:46]`–`[00:34:08]`):** Um reine Grauwerte ohne Geometrie-Schatten zu beurteilen, die Verbindung in **`Material Output (Displacement)`** vorübergehend per **`Strg + Rechtsklick + Ziehen`** durchtrennen (oder den **Displacement**-Node mit **`M`** muten). Nach der Prüfung die Displacement-Leitung wieder einstecken bzw. entmuten und den äußeren `Mix Shader (Shader)` zurück in `Material Output (Surface)` legen.

![Diffuse BSDF als temporärer Vorschau-Shader für einzelne Textur-Ausgänge](screenshots/06_diffuse_bsdf_debug_vorschau.jpg)

---

## 5. Displacement nur aufs Metall maskieren & „Gabor Value“ entdecken (`[00:34:15]`)

Um nur die Metallflächen zusätzlich mit feiner Struktur zu versehen, ohne das Glas zu verformen, wird die Maske im **Shader Editor** gezielt aufgeteilt (`[00:34:15]`–`[00:37:43]`):

1. `[00:34:15]` **Value-Zweig kontrastieren & Mix Color anlegen:** `Shift + A` → **Color → Brightness/Contrast** und `Shift + A` → **Color → Mix Color** (Typ `Color`, Modus **`Mix`**) hinzufügen; im `Mix`-Node die Checkbox **`Clamp Factor`** aktivieren. Dann verbinden:
   - **`Gabor Texture (Value)` → `Brightness/Contrast (Color)`** (Zwischenwert z. B. `Brightness = 0.000`, `Contrast = 1.300`)
   - **`Brightness/Contrast (Color)` → `Mix (B)`**
2. `[00:37:02]` **Glas-Anteil über Hauptmaske ausklammern:** Den Ausgang **`RGB Curves (Color)`** der Haupt-Glas/Metall-Maske per `Linksklick + Ziehen` sowohl in **`Mix (Factor)`** als auch in **`Mix (A)`** verbinden (falls A/B im Test vertauscht sind, Anschlüsse tauschen). Zum Prüfen **`Mix (Result)` → `Diffuse BSDF (Color)`** verbinden.
   - **Erwartetes Ergebnis / Warum (`[00:37:43]`):** In der Graustufen-Vorschau bleiben die Glasbereiche gleichmäßig glatt (`A`), während die dunklen Flecken/Vertiefungen (`B`) ausschließlich auf den Metallbahnen sichtbar sind.

![Gabor-Value-Ausgang über Mix Color nur auf die Metallflächen beschränkt](screenshots/07_gabor_value_mix_color_maske.jpg)

3. `[00:39:09]`–`[00:41:26]` **In Displacement testen:** **`Mix (Result)`** (über **`Invert Color (Color)`**, `Factor = 1.000`) in **`Displacement (Height)`** einstecken und wieder den äußeren **`Mix Shader (Shader)` → `Material Output (Surface)`** aktivieren.  
   - **Erwartetes Ergebnis:** Die Metallbahnen wirken oben leicht **abgerundet** statt flach; je nach Invertierung kann `Invert Color` die Richtung (Metall außen vs. Glas außen) umkehren (`[00:40:14]`–`[00:40:43]`).

![Abgerundetes Metall-Displacement und invertierter Glas/Metall-Vergleich](screenshots/08_metall_abrundung_displacement.jpg)

### Zweiter „RGB Curves“-Node statt „Brightness/Contrast“ (`[00:42:13]`–`[00:50:35]`)

1. `[00:42:13]` **Node ersetzen:** Da *Brightness/Contrast* zu schnell reines Schwarz/Weiß ohne Graustufen erzeugt (`[00:42:09]`), diesen Node per `Linksklick` + `X` löschen und stattdessen per `Shift + A` → **Color → RGB Curves** einen zweiten `RGB Curves`-Node (Kanal **`C`** für *Combined*) zwischen `Gabor Texture (Value)` und `Mix (B)` schalten.
2. `[00:43:15]` **Direkt in der Kurve invertieren:** Im neuen `RGB Curves`-Widget den linken Endpunkt per `Linksklick + Ziehen` nach oben links (`0.0, 1.0`) und den rechten Endpunkt nach unten rechts (`1.0, 0.0`) ziehen (eine abfallende konkave Kurve formen).  
   - **Warum (`[00:43:28]`):** Durch die fallende Kurve wird das Graustufensignal direkt invertiert und fein abgestuft – ein zusätzlicher `Invert Color`-Node vor dem `Mix` entfällt.

![Zweite RGB Curves (Kanal C) zur feinen Abstufung und direkten Invertierung](screenshots/09_zweite_rgb_curves_invertierung.jpg)

3. `[00:48:47]`–`[00:50:35]` **Parameter des Displacement-Nodes verstehen (`Object Space`):**
   - **Scale:** Im **Displacement**-Node auf **`Scale`** klicken, einen extrem kleinen Wert wie **`0.0003`** (bzw. `0.001`) eingeben und mit `Enter` bestätigen (bei unserer cm-großen Kugel zerreißen Werte wie `1.000` das Mesh sofort).
   - **Midlevel:** Auf **`Midlevel`** klicken: **`0.500`** verschiebt Werte unter `0.5` nach innen und über `0.5` nach außen; **`1.000`** zieht alle verschobenen Bereiche nach innen, sodass der ursprüngliche äußere Kugelradius erhalten bleibt (`[00:50:12]`–`[00:50:26]`).

![Parameter des Displacement-Nodes: Space, Height, Midlevel und Scale](screenshots/10_displacement_scale_und_midlevel.jpg)

> [!NOTE]
> **Kein Blur-Node im Shader Editor (`[00:51:13]`–`[00:52:42]`):** Blender besitzt im Shader Editor keinen direkten Weichzeichner-Node (*Blur*). Ein echter Blur ließe sich dort nur über ca. 16 leicht versetzte und wieder gemischte Textur-Kopien simulieren, was in der Praxis meist unpraktikabel ist.

### Durchbruch mit „Gabor Value“: Organische Löcher & weiche Übergänge (`[00:52:50]`–`[00:58:55]`)

1. `[00:52:50]`–`[00:53:22]` **Ausgänge vergleichen:** Per `Diffuse BSDF`-Vorschau zeigt sich: `Intensity` liefert nur unruhige Flecken, während **`Gabor Texture (Value)`** klare Streifen- und Zellstrukturen erzeugt – deshalb **`Value`** statt `Phase` fest in **`Brightness/Contrast (Color)`** stecken.
2. `[00:55:23]`–`[00:56:59]` **Kurve bereinigen:** In den Haupt-**RGB Curves** überflüssige/harte Zwischenpunkte per `Linksklick` auswählen und mit dem **`X`-Button** unten rechts im Kurven-Widget löschen; danach per `Linksklick + Ziehen` eine weiche S-Kurve formen (z. B. Zwischenpunkt bei `X = 0.4210`, `Y = 0.2727` in `11` bzw. final `0.7394 / 0.8674`).
   - **Erwartetes Ergebnis:** Im **3D-Viewport** entstehen organische, schwamm-/lochähnliche Vertiefungen mit wesentlich glatteren Rändern als zuvor mit `Phase`.
3. `[00:58:05]`–`[00:58:42]` **Finales Tuning der Grundform:** In der **Gabor Texture** (`3D`) die Felder auf **`Scale = 3.500`**, **`Frequency = 3.800`**, **`Anisotropy = 0.524`** und im **Brightness/Contrast** auf **`Brightness = 0.000`**, **`Contrast = 4.000`** einstellen.

![Organische Loch- und Streifenstruktur über Gabor Value und angepasste RGB Curves](screenshots/11_gabor_value_loecher_ergebnis.jpg)

![Weichere Formen mit angepasster Gabor-Skalierung und Frequenz](screenshots/12_weiche_uebergaenge_skalierung_35.jpg)

---

## 6. Normal Maps verstehen: „Wave Texture“ vs. „Noise Texture (Multifractal)“ (`[00:59:46]`)

Während **Displacement** echte Mesh-Geometrie verschiebt (und daher extrem viele Polygone benötigt), täuscht eine **Normal Map** feine Oberflächen-Details rein über die Lichtberechnung (Veränderung der Normalen-Richtung pro Pixel) vor – und ist durch ihre 3D-Richtungsinformation genauer als eine klassische Graustufen-Bump-Map (`[00:59:46]`–`[01:01:15]`, `[01:13:31]`–`[01:14:27]`).

### Erster Test mit „Wave Texture“ & „Normal Map“ (`[01:01:24]`–`[01:06:02]`)

1. `[01:02:08]`–`[01:03:27]` **Wave Texture anlegen:** Im **Shader Editor** `Shift + A` → **Texture → Wave Texture** wählen und einstellen: Typ **`Bands`**, Richtung **`Y`**, Profil **`Triangle`**, **`Scale = 9.800`**, **`Distortion = 4.900`**, **`Detail = 2.000`** (`Detail Scale = 1.000`, `Detail Roughness = 0.500`, `Phase Offset = 0.000`).
2. `[01:04:00]`–`[01:05:37]` **Normal Map dazwischenschalten:** Da der `Normal`-Eingang eines Shaders (violetter Socket) einen Vektor statt einer Farbe (gelber Socket) erwartet, `Shift + A` → **Vector → Normal Map** anlegen und konfigurieren:
   - **Space (1. Dropdown):** **`Object Space`** statt `Tangent Space` (funktioniert direkt mit prozeduralen 3D-Texturen ohne UV-Map, `[01:05:19]`).
   - **Convention (2. Dropdown):** **`OpenGL`** (Standard in Blender; *DirectX* invertiert den Grünkanal, `[01:05:31]`).
   - **Strength:** **`0.250`** für subtile Unebenheiten (`[01:05:37]`).
   - **Verbindung:** **`Wave Texture (Color)` → `Normal Map (Color)`** und **`Normal Map (Normal)` → `Diffuse BSDF (Normal)`** (bzw. `Metallic BSDF (Normal)`).

![Erster Normal-Map-Test mit Textur, Normal Map Node (Object Space) und Metall-Shader](screenshots/13_wave_texture_normal_map_test.jpg)

### Bessere Mikro-Struktur: „Noise Texture (Multifractal)“ (`[01:07:31]`–`[01:14:38]`)

1. `[01:10:12]`–`[01:11:55]` **Auf Noise Texture wechseln:** Da die *Wave Texture* zu streifig wirkt, den `Wave Texture`-Node per `Linksklick` + `X` löschen und stattdessen `Shift + A` → **Texture → Noise Texture** anlegen. Dimension auf **`3D`** belassen, das zweite Dropdown von `fBM` auf **`Multifractal`** umstellen und folgende Werte eingeben:
   - **`Scale = 23.300`** (sehr feinkörnige Struktur)
   - **`Detail = 10.200`** (hoher Detailgrad)
   - **`Roughness = 1.000`** (maximale Rauheit/Gesprenkeltheit)
   - **`Lacunarity = 4.800`** (später im Finalstand auf **`2.900`** verfeinert), **`Distortion = 0.000`**

![Noise Texture im Modus Multifractal (Detail 10, Roughness 1) für feine Mikrostruktur](screenshots/14_noise_texture_multifractal.jpg)

2. `[01:13:11]`–`[01:14:38]` **Mit Metall-Shader verbinden:** Im **Shader Editor** zunächst (zur Kontrolle in `14`) **`Noise Texture (Factor)` → `Diffuse BSDF (Color)`** prüfen, danach den **`Noise Texture (Factor)`**-Ausgang per `Linksklick + Ziehen` in **`Normal Map (Color)`** (`Object Space`, `OpenGL`, `Strength = 0.250`) legen und **`Normal Map (Normal)` → `Metallic BSDF (Normal)`** verbinden (und den äußeren `Mix Shader (Shader)` wieder in `Material Output (Surface)` stecken).
   - **Erwartetes Ergebnis:** Auf dem goldenen Metall erscheint im **3D-Viewport** eine feinkörnige, lichtabhängige Mikrostruktur, während die Geometrie unverändert bleibt und das Glas glatt bleibt.

![Noise Texture über Normal Map im Normal-Eingang des Metall-Shaders](screenshots/15_normal_map_im_metall_shader.jpg)

---

## 7. Angelaufene Metall-Patina über „Roughness“ & Math-Nodes (`[01:14:47]`)

Dieselbe *Noise Texture* lässt sich zusätzlich nutzen, um die Metalloberfläche stellenweise matt und leicht grünlich angelaufen wirken zu lassen (wie alterndes Metall / Grünspan, `[01:14:47]`–`[01:17:46]`):

1. `[01:15:26]`–`[01:16:33]` **Multiply-Node anlegen:** Im **Shader Editor** `Shift + A` → **Utilities → Math** (unter *Converter → Math*) wählen, im Operations-Dropdown **`Multiply`** auswählen (`Clamp` deaktiviert lassen), auf das untere `Value`-Feld klicken und **`-1.000`** + `Enter` eingeben. Dann **`Noise Texture (Factor)` → `Multiply (Value, oben)`** verbinden.
2. `[01:16:10]`–`[01:17:06]` **Add-Node dahinterschalten:** Mit `Shift + D` den `Math`-Node duplizieren (oder über `Shift + A` → **Utilities → Math** neu anlegen), Operation auf **`Add`** umstellen (`Clamp` aus) und im unteren `Value`-Feld **`0.500`** + `Enter` eingeben. Dann verbinden:
   - **`Multiply (Value)` → `Add (Value, oben)`**
   - **`Add (Value)` → `Glossy BSDF (Roughness)`** (am grünen `Glossy BSDF`).
   - **Erwartetes Ergebnis / Warum (`[01:16:38]`–`[01:17:29]`):** Durch `* -1` wird das Graustufensignal invertiert und mit `+ 0.500` in den nutzbaren positiven Roughness-Bereich geschoben: Nur an den gewünschten Rauschflecken wird der grüne `Glossy BSDF` matt/rau und tritt dort sichtbar als angelaufene Grünspan-Patina auf dem Goldmetall hervor.
3. `[01:17:37]` **Normal Map verfeinern:** Im **Normal Map**-Node `Strength` von `0.250` per `Linksklick` auf **`0.100`** + `Enter` herunterregeln, damit die Mikrostruktur wie ein dezenter metallischer Schimmer wirkt (`[01:17:42]`).

![Steuerung der Glossy-Roughness über Math-Nodes für angelaufene Patina-Stellen](screenshots/16_roughness_patina_gruenspan_effekt.jpg)

---

## 8. Mikro-Struktur per „Mix Color (Multiply)“ ins Metall-Displacement mischen (`[01:17:49]`)

Zum Schluss soll die feine *Noise Texture* im Live-Aufbau auch echte kleine Dellen im Displacement erzeugen – aber **ausschließlich auf dem Metall**, sodass das Glas glatt bleibt (`[01:17:49]`–`[01:20:28]`):

1. `[01:20:45]`–`[01:22:54]` **Schritt 1 – Noise nur aufs Metall maskieren:** Im **Shader Editor** per `Shift + A` → **Color → Mix Color** einen neuen `Mix`-Node (Typ `Color`, Modus **`Mix`**, Checkbox **`Clamp Factor`** aktiviert) anlegen und verbinden:
   - **Haupt-Maske (`RGB Curves` / `RGB to BW`) → `Mix (Factor)`** und **`Mix (A)`**
   - **`Noise Texture (Factor)` → `Mix (B)`**
   - Zum Prüfen **`Mix (Result)` → `Diffuse BSDF (Color)`** (bei vorübergehend abgeklemmtem `Displacement`) verbinden.
   - **Erwartetes Ergebnis (`[01:22:54]`):** In der `Diffuse BSDF`-Vorschau liegt das feine Rauschen sauber begrenzt ausschließlich innerhalb der Metallbahnen, während die Glasflächen gleichmäßig hell/glatt bleiben.

![Maskierung der Noise Texture über Mix Color auf die Metall-Flächen](screenshots/17_mix_color_maskierung_nur_metall.jpg)

2. `[01:23:32]`–`[01:24:35]` **Schritt 2 – Mit Haupt-Displacement kombinieren:** Einen zweiten **Mix Color**-Node (`Shift + A` → **Color → Mix Color**) anlegen, den Modus-Dropdown von `Mix` auf **`Multiply`** umstellen (`Clamp Factor` aktiv), die bestehende Haupt-Displacement-Map in **`Multiply (A)`** und das maskierte Ergebnis aus Schritt 1 in **`Multiply (B)`** stecken. Den Ausgang **`Multiply (Result)`** (über `Invert Color (Color)`) wieder in **`Displacement (Height)`** und den Haupt-`Mix Shader` zurück in `Material Output (Surface)` verbinden (`[01:24:13]`).

![Kombiniertes Displacement über Mix Color (Multiply) mit dellenartiger Mikrostruktur](screenshots/18_mix_color_multiply_displacement.jpg)

3. `[01:25:54]`–`[01:27:12]` **Schritt 3 – Stärke über „Brightness/Contrast“ dämpfen:** Da die Dellen mit *Multiply* zunächst zu stark hervorspringen (`[01:24:47]`), per `Shift + A` → **Color → Brightness/Contrast** einen Node direkt vor dem `Multiply`-Node einfügen (`Mix (Result)` → `Brightness/Contrast (Color)` → `Multiply (B)` bzw. im Test auf `A`/`B`) und **`Contrast`** testweise auf `-0.350`, `-0.700` bis **`-3.000`** (`Brightness = 0.000`) herunterregeln, um die Ausschläge abzuschwächen, bevor der Kurs um `[01:27:32]` in die Pause geht.

![Abschließendes Feintuning über Brightness/Contrast vor der Kurspause](screenshots/19_brightness_contrast_feintuning_stand.jpg)

---

## 9. Vollständiger Node-Tree (Referenz)

Die vier Detail-Screenshots zeigen den bereinigten Finalstand von `Material.006` auf `Cube` / `Cube.005` zum direkten Nachbauen aller Werte und Socket-Verbindungen (ohne den abgebrochenen `Multiply`/`-3.000`-Test aus Abschnitt 8.3, stattdessen mit sauberem `Brightness/Contrast` + `RGB Curves`-Zweig in `Mix (B)`):

1. **Links/Oben – `Gabor Texture`, `RGB Curves`, `Mix` & `Displacement`:**  
   - **`Gabor Texture`** (`3D`, `Scale = 3.500`, `Frequency = 3.800`, `Anisotropy = 0.524`) → **`Value`** in **`Brightness/Contrast (Color)`** (`Brightness = 0.000`, `Contrast = 4.000`).  
   - **`Brightness/Contrast (Color)`** teilt sich auf zwei **`RGB Curves`** (beide Kanal `C`):  
     - **Obere `RGB Curves`** (S-Kurve mit Punkt `0.7394 / 0.8674`) → **`Color`** in **`RGB to BW (Color)`**; dessen **`Val`** geht via Reroute in **`Mix (Color, Mix) → Factor`** UND in den äußeren **`Mix Shader (Factor)`**.  
     - **Mittlere `RGB Curves`** (invertiert von oben links nach unten rechts, Punkt `0.2421 / 0.8257`) → **`Color`** in **`Mix (Color, Mix) → A`**.  
   - **`Mix (Color, Mix)`** (`Clamp Result` + `Clamp Factor` beide aktiv) → **`Result`** in **`Displacement (Height)`** (`Object Space`, `Midlevel = 0.500`, `Scale = 0.0003`) → **`Displacement`** in **`Material Output (Displacement)`**.

![Shader-Referenz 1: Gabor Texture, RGB Curves, Mix und Displacement](screenshots/ref_shader_01_gabor_curves_displacement.png)

2. **Mitte – `Noise Texture`, `Normal Map`, Patina & `Mix Shader`:**  
   - **`Noise Texture`** (`3D`, `Multifractal`, `Scale = 23.300`, `Detail = 10.200`, `Roughness = 1.000`, `Lacunarity = 2.900`, `Distortion = 0.000`) → Ausgang **`Factor`** verzweigt sich in drei Stränge:  
     1. **`Normal Map (Color)`** (`Object Space`, `OpenGL`, `Strength = 0.100`) → **`Normal`** in **`Metallic BSDF (Normal)`** (`Multiscatter GGX`, `F82 Tint`, `Roughness = 0.295`);  
     2. **`Brightness/Contrast (Color)`** (`Brightness = 0.600`, `Contrast = -0.300`) → **`Color`** in die **untere `RGB Curves (Color)`** (Punkt `1.0000 / 0.5050`) → **`Color`** nach oben in **`Mix (Color, Mix) → B`**;  
     3. **`Math (Multiply, -1.000)`** → **`Value`** in **`Math (Add, 0.500)`** → **`Value`** in **`Glossy BSDF (Roughness)`** (grün, `Multiscatter GGX`).  
   - **`Metallic BSDF (BSDF)`** (oben) und **`Glossy BSDF (BSDF)`** (unten) laufen in den inneren **`Mix Shader`** (`Factor = 0.332`) → dessen **`Shader`** geht in den **oberen** `Shader`-Eingang des äußeren **`Mix Shader`** → **`Material Output (Surface)`**.

![Shader-Referenz 2: Noise Texture, Normal Map, Patina und Mix Shader](screenshots/ref_shader_02_noise_normal_patina_mix.png)

3. **Unten/Rechts – `Glossy BSDF` (Patina) & Übergang zum Glas-Zweig:**  
   Zeigt die vollständige Verzweigung aus **`Noise Texture (Factor)`** in **`Multiply` → `Add` → `Glossy BSDF (Roughness)`** sowie die Weiterleitung des Glas-**`Mix Shader (Shader)`** in den **unteren** `Shader`-Eingang des äußeren **`Mix Shader`**.

![Shader-Referenz 3: Patina Glossy BSDF und Verzweigung zum Fresnel-Glas](screenshots/ref_shader_03_patina_glossy_und_fresnel.png)

4. **Unten – `Fresnel` & Dual-`Glass BSDF`:**  
   **`Fresnel (Factor)`** (`IOR = 1.700`) steuert den Glas-**`Mix Shader (Factor)`** zwischen dem violetten **`Glass BSDF`** (oberer `Shader`-Eingang) und dem hellblauen **`Glass BSDF`** (unterer `Shader`-Eingang; beide `Multiscatter GGX`, `Roughness = 0.112`, `IOR = 1.500`).

![Shader-Referenz 4: Fresnel und beide Glass BSDFs](screenshots/ref_shader_04_fresnel_dual_glass.png)

---

## 10. Shortcut- & Parameter-Cheat-Sheet

| Shortcut / Workflow | Funktion im Shader Editor |
| :--- | :--- |
| **`Shift + A`** | Add-Menü öffnen, um neue Shader-, Texture-, Color-, Vector- oder Math-Nodes einzufügen |
| **`M`** | Ausgewählten Node **muten** (temporär deaktivieren, ohne Verbindungen zu löschen) |
| **`Strg + Rechtsklick + Ziehen`** | Bestehende Node-Verbindung sauber durchtrennen (Cut Links) |
| **`X`** oder **`Entf`** | Ausgewählte(n) Node(s) löschen |
| **`Diffuse BSDF` → `Material Output`** | Schneller Debug-Ersatz für fehlende *Viewer Node* im Shader Editor (zeigt Masken als Graustufen; dazu `Displacement` temporär abklemmen/muten) |
| **Displacement** vs. **Vector Displacement** | *Displacement* verschiebt entlang der Flächennormalen (`Height`); *Vector Displacement* erwartet echte XYZ-Vektoren |
| **RGB Curves** (von oben links nach unten rechts) | Steuert weiche Grauabstufungen und invertiert Schwarz/Weiß direkt ohne extra *Invert Color*-Node |

### Verwendete Shader-Nodes & Schlüsselparameter (Überblick)

| Node / Bereich | Wichtige Einstellungen |
| :--- | :--- |
| **Gabor Texture** (Grundform) | `3D`, `Scale = 3.500`, `Frequency = 3.800`, `Anisotropy = 0.524` (Ausgang: **`Value`** statt `Phase`) |
| **Displacement** | `Object Space`, `Midlevel = 0.500` (bzw. `1.000` getestet), `Scale = 0.0003` (sehr klein bei `cm`-Objekten!) |
| **Noise Texture** (Mikro-Struktur) | `3D`, `Multifractal`, `Scale = 23.300`, `Detail = 10.200`, `Roughness = 1.000`, `Lacunarity = 2.900`, `Distortion = 0.000` (Ausgang: **`Factor`**) |
| **Normal Map** | `Object Space`, `OpenGL`, `Strength = 0.250` (final `0.100`), **`Normal`** verbunden mit `Metallic BSDF → Normal` |
| **Patina-Logik (`Glossy BSDF`)** | `Noise (Factor)` → `Math (Multiply, -1.000)` → `Math (Add, 0.500)` → `Glossy BSDF → Roughness` |
| **Metall-Maskierung (`Mix Color`)** | Live-Test: 1. `Mix` (`Clamp Factor`) trennt Glas/Metall; 2. `Multiply` + `Brightness/Contrast` (`-3.000`) dämpft; Finalstand (`ref_shader_01`/`02`): `Brightness/Contrast (0.600 / -0.300)` → `RGB Curves` → `Mix (Color, Mix, B)` |

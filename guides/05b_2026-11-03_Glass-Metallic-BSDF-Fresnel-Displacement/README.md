# Blender 5.2 – Teil 5b: Prozedurale Shader kombinieren (Glass, Metallic, Fresnel, Klarlack & Displacement)

- **Quelle:** `D:\BlenderVids\Video_2026-11-03_18-09-31.mp4`
- **Videodauer:** `00:35:14` (inhaltlicher Blender-Teil bis `[00:30:47]`; danach Verabschiedung/Meeting-Ausklang ohne weitere Blender-Aktionen bis `[00:35:14]`)
- **Erkannte Software-Version:** **Blender 5.2.0 LTS** (Fortsetzung von `uebung-001.blend`, Objekt `Cube` / `Cube.005`, Material `Material.006`)
- **Ziel des Teils:** Die in Teil 5a begonnene prozedurale Schwarz-Weiß-Maske (`Gabor Texture` + `Brightness/Contrast`) nutzen, um ein zweigeteiltes **Glas-/Metall-Material** über spezialisierte BSDF-Nodes aufzubauen, die Maskenkante mit **RGB Curves** zu schärfen, das Metall mit einem **Glossy BSDF**-Klarlack und das Glas mit einem **Fresnel**-Farbverlauf zu veredeln und schließlich über **Displacement Only** echtes geometrisches Relief zu erzeugen.

> [!NOTE]
> **Einordnung im Kurs:** Dieses Video schließt nahtlos an Teil 5a an: Im *Shader Editor* liegt bereits eine prozedurale Maske (`Gabor Texture → Brightness/Contrast`) auf der per *Cast*-Modifier (`Sphere`) zur Kugel geformten Geometrie. Bis `[00:30:47]` werden die Shader-Zweige für Glas, Metall, Klarlack, Fresnel und Displacement fertiggestellt. Ab `[00:30:47]` erfolgt die Verabschiedung und das Ende der Bildschirmfreigabe; die restlichen Minuten bis `[00:35:14]` enthalten keine weiteren Blender-Schritte.

---

## Inhaltsverzeichnis

1. [Glass BSDF als Basis-Shader für den Glas-Anteil (`[00:00:01]`)](#1-glass-bsdf-als-basis-shader-für-den-glas-anteil-000001)
2. [Metallic BSDF, Fresnel (F82 Tint) & Edge Tint per Drag & Drop (`[00:01:36]`)](#2-metallic-bsdf-fresnel-f82-tint--edge-tint-per-drag--drop-000136)
3. [Maskenkanten schärfen mit „RGB Curves“ & „RGB to BW“ (`[00:05:52]`)](#3-maskenkanten-schärfen-mit-rgb-curves--rgb-to-bw-000552)
4. [Klarlack-Effekt über das Metall: „Add Shader“ vs. „Mix Shader + Glossy BSDF“ (`[00:09:24]`)](#4-klarlack-effekt-über-das-metall-add-shader-vs-mix-shader--glossy-bsdf-000924)
5. [Blickwinkel-abhängige Glasfärbung mit „Fresnel“-Node (`[00:14:22]`)](#5-blickwinkel-abhängige-glasfärbung-mit-fresnel-node-001422)
6. [Echtes Displacement aktivieren: „Displacement Only“, „Vector Displacement“ & „Invert Color“ (`[00:20:27]`)](#6-echtes-displacement-aktivieren-displacement-only-vector-displacement--invert-color-002027)
7. [„Displacement“ vs. „Vector Displacement“, Subdivision Level 8 & Abschluss (`[00:26:17]`)](#7-displacement-vs-vector-displacement-subdivision-level-8--abschluss-002617)
8. [Shortcut- & Parameter-Cheat-Sheet](#8-shortcut---parameter-cheat-sheet)

---

## 1. Glass BSDF als Basis-Shader für den Glas-Anteil (`[00:00:01]`)

Statt alles über einen einzigen *Principled BSDF* zu lösen, nutzt der Kurs im **Shader Editor** (Material-Kontext `Object`, aktives Material `Material.006` am Objekt `Cube` / `Cube.005`) spezialisierte BSDF-Nodes. Im **3D Viewport** darüber bleibt die Ansicht auf **Viewport Shading: Rendered** (*Cycles*), damit jede Node-Änderung sofort sichtbar wird (`[00:00:02]`):

1. `[00:00:02]` **Glass BSDF hinzufügen & verdrahten:** Im *Shader Editor* mit dem Mauszeiger über den Arbeitsbereich fahren, `Shift + A` → **Shader** → **Glass BSDF** wählen und per `Linksklick` links neben dem vorhandenen **Mix Shader** absetzen (falls dort noch ein alter Platzhalter-Shader steckt, diesen anklicken und mit `X` löschen). Vom grünen **`BSDF`**-Ausgang des **Glass BSDF** per `Linksklick-Drag` eine Verbindung in den **oberen** **`Shader`**-Eingang des **Mix Shader** ziehen (im *Mix Shader → Factor* steckt bereits die Ausgangsmaske aus Teil 5a: `Brightness/Contrast → Color`, und `Mix Shader → Shader` führt zu `Material Output → Surface`).
   - *Warum spezialisierte BSDFs?* Sie bieten gezielte Parameter für genau einen Materialtyp ohne den Ballast eines Universal-Shaders (`[00:00:12]`).
2. `[00:00:46]` **Verteilung, Glasfarbe & Brechungsindex einstellen:** Im **Glass BSDF** das Dropdown **Distribution** auf **`Multiscatter GGX`** belassen. Per `Linksklick` auf das Farbfeld neben **Color** klicken und im Farbwähler ein helles Eisblau einstellen. Das Feld **IOR** (*Index of Refraction*) bleibt auf **`1.500`** (realistischer Standardwert für echtes Glas, `[00:01:03]`).
3. `[00:01:15]` **Streuung (Roughness) dosieren:** Per `Linksklick-Drag` im Zahlenfeld **Roughness** (oder `Linksklick` → Wert eintippen → `Enter`) den Wert leicht anheben – zunächst auf **`0.054`**, kurz darauf für eine etwas milchigere Lichtstreuung auf **`0.083`**.
   - *Erwartetes sichtbares Ergebnis:* Im *Rendered*-Viewport erscheinen die schwarzen Maskenbereiche (`Factor = 0`, also der obere *Mix Shader*-Eingang) als leicht bläuliches, realistisch lichtbrechendes Glas.

![Glass BSDF mit Blaufärbung, IOR 1.500 und Roughness](screenshots/01_glass_bsdf_setup.jpg)

---

## 2. Metallic BSDF, Fresnel (F82 Tint) & Edge Tint per Drag & Drop (`[00:01:36]`)

Für den zweiten Bereich der Maske (die hellen Flächen mit `Factor = 1`) folgt im **Shader Editor** ein dedizierter Metall-Shader (`[00:01:51]`):

1. `[00:01:51]` **Metallic BSDF anlegen & verbinden:** Im *Shader Editor* über `Shift + A` → **Shader** → **Metallic BSDF** hinzufügen, unterhalb des *Glass BSDF* per `Linksklick` absetzen und den grünen **`BSDF`**-Ausgang per `Linksklick-Drag` in den **unteren** **`Shader`**-Eingang des **Mix Shader** ziehen (`[00:01:52]`).
2. `[00:02:07]` **Fresnel-Methode & Rauheit konfigurieren:** Im **Metallic BSDF** bleiben das obere Dropdown (**Distribution**) auf **`Multiscatter GGX`** und das zweite Dropdown (**Fresnel Method**) auf **`F82 Tint`** (`[00:02:11]`). Anschließend den Wert in **Roughness** per `Linksklick-Drag` oder Direkteingabe von `0.500` auf ca. **`0.282`** (im nächsten Schritt leicht auf **`0.295`**) senken, damit das Metall seidig-matt glänzt (`[00:02:19]`).
   - *Was bedeutet Fresnel (`[00:02:32]`)?* Der Fresnel-Effekt steuert die Spiegelung abhängig vom Betrachtungs- bzw. Einfallswinkel (wie bei einer Wasseroberfläche: blickt man steil nach unten, sieht man durch bis auf den Grund; blickt man flach über die Fläche, spiegelt sie stark).

![Metallic BSDF mit F82 Tint und reduzierter Roughness](screenshots/02_metallic_bsdf_f82_tint.jpg)

3. `[00:03:42]` **Grundfarbe wählen:** Auf das Farbfeld neben **Base Color** im **Metallic BSDF** klicken und im Farbwähler einen warmen Goldton auswählen (`[00:03:52]`).
4. `[00:04:27]` **Praxis-Trick für Edge Tint (Farbe per Drag & Drop kopieren):** Mit gedrückter **linker Maustaste** auf das gelbe Farbfeld von **Base Color** klicken, den Zeiger direkt auf das weiße Farbfeld von **Edge Tint** ziehen und die Maustaste loslassen (überträgt exakt denselben Farbwert). Danach per `Linksklick` das Farbfeld von **Edge Tint** öffnen und dort lediglich Sättigung/Helligkeit leicht kräftiger einstellen (`[00:04:34]`).
   - *Erwartetes sichtbares Ergebnis (`[00:04:01]`):* Streiflicht-Kanten der goldenen Metallflächen zeigen nun eine intensivere goldene Kantenfärbung, ohne unnatürlich auszusehen (`[00:04:59]`). **Anisotropy** (`0.000`) und **Rotation** (`0.000`) bleiben ungenutzt (`[00:05:14]`–`[00:05:36]`).

![Base Color und abgeleitete Edge Tint im Metallic BSDF](screenshots/03_metallic_base_color_edge_tint.jpg)

---

## 3. Maskenkanten schärfen mit „RGB Curves“ & „RGB to BW“ (`[00:05:52]`)

Beim genaueren Hinsehen zeigt die Kugel im *3D Viewport (Rendered)* an den Übergängen zwischen Gold und Glas noch halbtransparente, verwaschene Ränder (`[00:06:06]`):

1. `[00:06:14]` **Rohe Maske direkt am Material Output prüfen:** Im *Shader Editor* vom gelben **`Color`**-Ausgang des **Brightness/Contrast**-Nodes (`Brightness = -0.300`, `Contrast = 3.100`) per `Linksklick-Drag` eine direkte Test-Verbindung auf **`Material Output → Surface`** ziehen (die bestehende Verbindung zum *Mix Shader* wird dadurch vorübergehend gelöst). Im Viewport wird der Grund sichtbar: Zwischen Schwarz und Weiß liegen noch graue Übergangsbereiche, weil die Maske nicht überall 100 % reines Weiß erreicht (`[00:06:28]`).

![Masken-Vorschau zeigt Grautöne an den Übergängen](screenshots/04_maske_weiche_raender_problem.jpg)

2. `[00:07:11]` **RGB Curves in die Vorschau-Leitung einfügen:** Im *Shader Editor* `Shift + A` → **Color** → **RGB Curves** wählen und den Node per `Linksklick` direkt auf die Verbindung zwischen **Brightness/Contrast → Color** und **Material Output → Surface** ablegen (sodass `Brightness/Contrast → Color` in `RGB Curves → Color` und `RGB Curves → Color` in `Material Output → Surface` mündet). Oben im Node bleibt der Kanal-Button **`C`** (*Combined*, blau markiert) aktiv (`[00:07:19]`–`[00:07:29]`).
3. `[00:07:41]` **Kontrollpunkt setzen & Steigung verschärfen:** Einmal mit `Linksklick` in die Mitte der diagonalen Kurve klicken, um einen Kontrollpunkt zu erzeugen, und diesen per `Linksklick-Drag` weit ins **linke obere Eck** ziehen (oder unten in den beiden Koordinatenfeldern `X = 0.0526`, `Y = 0.9431` eintragen; `Factor` bleibt `1.000`).
   - *Warum nicht exakt bis ganz in die Ecke (`0 / 1`)?* Der winzige Abstand verhindert harte Treppchen-Artefakte an den Rändern, während alle Grautöne im Viewport zu klarem Weiß hochgezogen werden (`[00:08:00]`–`[00:08:33]`).

![RGB Curves im Combined-Modus zieht Grautöne auf hartes Weiß](screenshots/05_rgb_curves_maske_schaerfen.jpg)

4. `[00:08:37]` **RGB to BW zwischenschalten & Shader-Ausgang wiederherstellen:** Zuerst wieder den Ausgang **`Mix Shader → Shader`** per `Linksklick-Drag` in **`Material Output → Surface`** zurückstecken. Danach optional `Shift + A` → **Color** → **RGB to BW** hinzufügen, **`RGB Curves → Color`** mit **`RGB to BW → Color`** verbinden und den grauen Ausgang **`RGB to BW → Val`** in **`Mix Shader → Factor`** stecken (`[00:08:50]`).
   - *Hinweis & Ergebnis (`[00:08:54]`):* Blender wandelt Gelb-zu-Grau-Verbindungen beim Einstecken in einen grauen *Factor*-Socket zwar automatisch um, ein expliziter *RGB to BW*-Node macht den Maskenfluss im Node-Tree aber sauber lesbar. Im Viewport sind Goldmetall und blaues Glas nun gestochen scharf getrennt (`[00:09:12]`).

![RGB to BW und sauber getrennte Metall- und Glasbereiche](screenshots/06_rgb_to_bw_saubere_trennung.jpg)

---

## 4. Klarlack-Effekt über das Metall: „Add Shader“ vs. „Mix Shader + Glossy BSDF“ (`[00:09:24]`)

Um dem matten Gold-Metall eine zusätzliche glänzende Klarlack-Schicht zu geben, testet der Kurs im **Shader Editor** zwei Wege (`[00:09:55]`):

1. `[00:10:17]` **Test mit Glossy BSDF & Add Shader:** `Shift + A` → **Shader** → **Glossy BSDF** (`Multiscatter GGX`) sowie `Shift + A` → **Shader** → **Add Shader** hinzufügen. **`Metallic BSDF → BSDF`** in den **oberen** **`Shader`**-Eingang und **`Glossy BSDF → BSDF`** in den **unteren** **`Shader`**-Eingang des **Add Shader** stecken; **`Add Shader → Shader`** führt in den **unteren** **`Shader`**-Eingang des Haupt-**Mix Shader** (`[00:10:28]`).
   - *Warum `Add Shader` hier problematisch ist (`[00:10:49]`):* *Add Shader* addiert beide Lichtantworten ungebremst (das Metall wirkt schnell überstrahlt/unphysikalisch hell) und bietet keinen eigenen Misch-Regler (`Factor`), um den Glanzanteil sauber zu dosieren (`[00:10:54]`).

![Test mit Add Shader und Glossy BSDF](screenshots/07_glossy_add_shader_test.jpg)

2. `[00:11:04]` **Add Shader durch Mix Shader ersetzen:** Den **Add Shader** anklicken, mit `X` löschen und stattdessen `Shift + A` → **Shader** → **Mix Shader** einfügen. **`Metallic BSDF → BSDF`** in den **oberen** **`Shader`**-Eingang, **`Glossy BSDF → BSDF`** in den **unteren** **`Shader`**-Eingang und **`Mix Shader → Shader`** in den **unteren** **`Shader`**-Eingang des Haupt-**Mix Shader** verbinden (`[00:11:19]`).
3. `[00:11:45]` **Klarlack-Glanz im Glossy BSDF einstellen:** Im **Glossy BSDF** (`Multiscatter GGX`) den Wert **Roughness** stark auf **`0.062`** absenken, damit fast nur eine scharfe Oberflächenspiegelung übrig bleibt. Optional über ein `Linksklick` auf **Color** eine dezente Tönung (im Video leicht gelblich-grün) für einen subtilen Farbakzent setzen (`[00:12:07]`–`[00:12:24]`).
4. `[00:12:31]` **Klarlack-Anteil dosieren:** Im neuen **Mix Shader** den **Factor** per `Linksklick-Drag` oder Direkteingabe von `0.500` auf ca. **`0.332`** (ca. `0.3`) stellen (`[00:13:27]`).
   - *Erwartetes sichtbares Ergebnis (`[00:13:05]`–`[00:14:12]`):* Über den matten Goldflächen liegt nun eine klare, lichtreflektierende Lackschicht, während der Glas-Zweig am oberen Eingang des Haupt-*Mix Shader* komplett unabhängig davon bleibt.

![Mix Shader mit Glossy BSDF als Klarlack über dem Metall](screenshots/08_glossy_mix_shader_klarlack.jpg)

---

## 5. Blickwinkel-abhängige Glasfärbung mit „Fresnel“-Node (`[00:14:22]`)

Als Nächstes soll auch der blaue Glasbereich im **Shader Editor** einen vom Blickwinkel abhängigen Farbverlauf bekommen (`[00:15:26]`):

1. `[00:15:48]` **Verworfener ColorRamp-Versuch:** Ein erster Test mit `Shift + A` → **Converter** → **ColorRamp** (`ColorRamp → Color` in `Glass BSDF → Color`, ohne Input im `ColorRamp → Factor`) wird wieder gelöscht (`X`), weil die beiden Farben (Hellblau `#42C9FFFF` und Rot) bei statischem `Factor = 0.500` nur gleichmäßig zu einer einzigen Mischfarbe verrührt werden (`[00:16:22]`–`[00:16:29]`).

![Verworfener ColorRamp-Test im Glas-Zweig](screenshots/09_colorramp_glas_test.jpg)

2. `[00:16:36]` **Fresnel + zwei Glass BSDFs aufbauen:** `Shift + A` → **Input** → **Fresnel** und `Shift + A` → **Shader** → **Mix Shader** hinzufügen. Den vorhandenen blauen **Glass BSDF** (mit `Roughness = 0.112`, `IOR = 1.500`) per `Linksklick` markieren, mit `Shift + D` duplizieren, darunter platzieren und im Duplikat auf **Color** klicken, um ihn **lila** einzufärben. Anschließend verdrahten: **`Fresnel → Factor`** in **`Mix Shader → Factor`**, blauer **`Glass BSDF → BSDF`** in den **oberen** **`Shader`**-Eingang, lila **`Glass BSDF → BSDF`** in den **unteren** **`Shader`**-Eingang und **`Mix Shader → Shader`** in den **oberen** **`Shader`**-Eingang des Haupt-**Mix Shader** (`[00:17:01]`–`[00:17:56]`).
3. `[00:18:21]` **Fresnel-IOR erhöhen:** Im **Fresnel**-Node den Wert **IOR** von `1.450`/`1.500` auf **`2.000`** erhöhen, damit der äußere lila Streiflicht-Rand deutlich sichtbar wird (`[00:18:25]`).
   - *Erwartetes sichtbares Ergebnis (`[00:18:42]`–`[00:18:53]`):* Weil *Fresnel* vom Kamerawinkel abhängt, färbt sich beim Drehen der Ansicht immer der äußere Rand der Kugel lila und die der Kamera zugewandte Mitte bleibt blau.

![Fresnel-Node steuert den Mix zweier Glass-BSDF-Shader](screenshots/10_fresnel_glas_zwei_shader.jpg)

4. `[00:18:57]` **Eingänge tauschen & Übergang verfeinern:** Am Glas-**Mix Shader** die beiden *Glass BSDF*-Verbindungen tauschen — lila **`Glass BSDF → BSDF`** in den **oberen** **`Shader`**-Eingang, blauer **`Glass BSDF → BSDF`** in den **unteren** **`Shader`**-Eingang — und im **Fresnel**-Node per `Linksklick` auf **IOR** **`1.7`** eintippen und mit `Enter` bestätigen (`1.700`, `[00:19:42]`–`[00:19:50]`). Dadurch wird der zweifarbige Farbverlauf weicher und ausgewogener.
5. `[00:20:01]` **Vorteil des prozeduralen Setups:** Da alle Muster und Übergänge rein mathematisch berechnet werden, lässt sich die Szene beliebig hochauflösend rendern, ohne dass Texturen pixelig werden (`[00:20:25]`).

![Feinjustierter Fresnel-Übergang und vollständiger Shader-Tree](screenshots/11_fresnel_glas_uebergang_final.jpg)

---

## 6. Echtes Displacement aktivieren: „Displacement Only“, „Vector Displacement“ & „Invert Color“ (`[00:20:27]`)

Bisher ist die Kugeloberfläche trotz Materialwechsel geometrisch glatt. Über den **Displacement**-Eingang des *Material Output* soll echte 3D-Struktur entstehen (`[00:20:59]`):

1. `[00:21:10]` **Displacement im Material aktivieren:** Rechts im **Properties**-Editor auf das Tab **Material Properties** (rotes Kugel-Icon) wechseln, das Panel **Settings** → Unterabschnitt **Surface** aufklappen und das Dropdown **Displacement** per `Linksklick` von *Bump Only* auf **`Displacement Only`** umstellen (`[00:21:19]`).
   - *Unterschied (`[00:21:25]`–`[00:22:07]`):* *Bump Only* simuliert Unebenheiten nur optisch über Licht und Schatten; *Displacement Only* verschiebt dagegen echte Mesh-Geometrie (im Viewport unter *Cycles* sofort sichtbar, sofern ausreichend Unterteilung vorhanden ist).

![Material Settings auf Displacement Only umstellen](screenshots/12_material_settings_displacement_only.jpg)

2. `[00:22:26]` **Vector Displacement hinzufügen & anschließen:** Zurück im **Shader Editor** `Shift + A` → **Vector** → **Vector Displacement** hinzufügen. Den gelben Ausgang **`RGB Curves → Color`** per `Linksklick-Drag` in **`Vector Displacement → Vector`** (violetter Eingang) ziehen und **`Vector Displacement → Displacement`** mit **`Material Output → Displacement`** verbinden (`[00:22:47]`–`[00:22:59]`).
3. `[00:23:36]` **Koordinatenraum & extrem kleine Skalierung setzen:** Im **Vector Displacement**-Node das Dropdown von *Tangent Space* auf **`Object Space`** umstellen, **Midlevel** auf **`0.000`** belassen und per `Linksklick` auf **Scale** zuerst **`0.0002`** eintippen (`Enter`, `[00:23:44]`), da schon Werte um `1.000` oder `0.100` die Kugel sofort massiv verzerren (`[00:23:04]`).

![Vector Displacement Node im Object Space mit kleiner Skalierung](screenshots/13_vector_displacement_object_space.jpg)

4. `[00:24:11]` **Subdivision-Auflösung im Modifier erhöhen:** Rechts im **Properties**-Editor auf **Modifiers** (blaues Schraubenschlüssel-Icon) wechseln und im obersten **Subdivision Surface**-Modifier (`Catmull-Clark`) den Slider **Levels Viewport** von `4` auf das Slider-Maximum **`6`** ziehen (`[00:24:13]`, steigt auf ca. `486.197 Verts`).
5. `[00:24:34]` **Richtung mit Invert Color umkehren & Scale auf `0.001` setzen:** Weil zunächst die Glasflächen statt der Metallflächen nach außen gedrückt werden, im **Shader Editor** `Shift + A` → **Color** → **Invert Color** hinzufügen und auf die Leitung zwischen **RGB Curves → Color** und **Vector Displacement → Vector** setzen (`Factor = 1.000`; also `RGB Curves → Color` → `Invert Color → Color` → `Vector Displacement → Vector`). Außerdem **Vector Displacement → Scale** auf **`0.001`** anheben (`[00:24:41]`–`[00:25:02]`).
   - *Erwartetes sichtbares Ergebnis (`[00:24:54]`):* Schwarz und Weiß der Displacement-Maske sind umgekehrt, sodass nun die goldenen Metall-Areale erhaben als echtes Relief aus der Glaskugel heraustreten (während `RGB to BW → Mix Shader` weiter unverändert von `RGB Curves → Color` gespeist wird).

![Invert Color kehrt die Maske um und hebt das Metall hervor](screenshots/14_invert_color_und_subdivision.jpg)

---

## 7. „Displacement“ vs. „Vector Displacement“, Subdivision Level 8 & Abschluss (`[00:26:17]`)

Zum Abschluss verfeinert der Kurs die Geometrie-Auflösung und prüft die beiden Displacement-Nodes im Vergleich:

1. `[00:25:12]` **Geheimtipp für Subdivision (Slider-Limit überschreiben):** In **Properties → Modifiers → Subdivision Surface** per `Linksklick` direkt in das Zahlenfeld **Levels Viewport** (aktuell `6`) klicken, **`8`** eintippen und mit `Enter` bestätigen (`[00:25:19]`). Die Statusleiste unten rechts zeigt nun `Verts: 854,837 | Faces: 852,922`, wodurch die scharfen Kanten des Reliefs deutlich sauberer ausgeprägt werden (`[00:25:24]`).
2. `[00:26:28]` **Gegentest mit dem regulären Displacement-Node (`[00:26:31]`):** Da *Vector Displacement* mit einem Graustufen-Input die Kugel leicht seitlich in eine Richtung verschiebt *(weil ein Grauwert in allen drei RGB-Kanälen identisch ist und im Object Space diagonal entlang `(1, 1, 1)` verschiebt)*, testet der Kurs kurz im **Shader Editor** `Shift + A` → **Vector** → **Displacement** (`Object Space`, `Height = 0.000`, `Midlevel = 0.500`, `Scale = 0.010`) samt `Shift + A` → **Vector** → **Normal Map**: **`Invert Color → Color`** zusätzlich in **`Normal Map → Color`** stecken, **`Normal Map → Normal`** in **`Displacement → Normal`** und **`Displacement → Displacement`** testweise auf **`Material Output → Displacement`** legen (inkl. Test des `Space`-Dropdowns in *Normal Map* zwischen `Tangent Space` und `Object Space`, `[00:26:35]`–`[00:27:04]`).

![Gegentest mit regulärem Displacement-Node und Subdivision Level 8](screenshots/15_displacement_node_vergleich.jpg)

3. `[00:27:27]` **Finale Entscheidung & Speichern:** Die beiden Test-Nodes (*Displacement* und *Normal Map*) wieder markieren, mit `X` löschen und **`Vector Displacement → Displacement`** (`Object Space`, `Midlevel = 0.000`, `Scale = 0.001`) erneut in **`Material Output → Displacement`** stecken (`Ctrl + S` zum Speichern). Im *Rendered*-Viewport entsteht echte, lichtreaktive Relief-Geometrie entlang der prozeduralen Maske (`[00:27:53]`–`[00:28:15]`).
   - *Ausblick (`[00:28:55]`–`[00:29:59]`):* Eine integrierte *Blur*-Node gibt es im *Shader Editor* nicht; für abgerundetere Übergänge müsste man die Maske weicher aufbauen oder in der nächsten Sitzung weiter verfeinern.

![Finaler Shader-Aufbau mit Vector Displacement auf der Kugel](screenshots/16_finales_material_node_tree.jpg)

---

## 8. Shortcut- & Parameter-Cheat-Sheet

| Shortcut / Menü | Funktion |
| :--- | :--- |
| `Shift + A` (*Shader Editor*) | Neuen Shader-, Color-, Input- oder Vector-Node hinzufügen |
| `Shift + D` (*Shader Editor*) | Ausgewählten Node (z. B. *Glass BSDF*) duplizieren |
| Drag & Drop auf Farbfeld | Farbe direkt von einem Socket (z. B. *Base Color*) auf einen anderen (*Edge Tint*) kopieren |
| Direkte Zahleneingabe im Slider | Erlaubt Werte oberhalb des normalen Slider-Limits (z. B. `Subdivision Levels Viewport = 8`) |
| *Material Properties → Settings → Surface* | **Displacement** von *Bump Only* auf *Displacement Only* (oder *Displacement and Bump*) umstellen |

### Verwendete Shader-Nodes & Schlüsselparameter (Überblick)

| Node / Einstellung | Wichtige Parameter im Beispiel |
| :--- | :--- |
| **Gabor Texture → Brightness/Contrast** | Basis-Maske aus Teil 5a (`Brightness = -0.300`, `Contrast = 3.100`) |
| **RGB Curves** | Kanal `C` (*Combined*), Kontrollpunkt weit oben links (`~0.05 / ~0.94`) für harte Maskenkante |
| **RGB to BW** | Explizite Umwandlung des Masken-Outputs (`Color → Val`) für `Mix Shader → Factor` |
| **Glass BSDF (Blau & Lila)** | `Multiscatter GGX`, `Roughness = 0.054–0.112`, `IOR = 1.500`, gemischt über **Fresnel** (`IOR = 1.700`) |
| **Metallic BSDF** | `Multiscatter GGX`, `Fresnel Method = F82 Tint`, `Roughness = 0.295`, Goldton in `Base Color` & `Edge Tint` |
| **Glossy BSDF (Klarlack)** | `Multiscatter GGX`, `Roughness = 0.062`, über **Mix Shader** (`Factor = 0.332`) auf *Metallic BSDF* gemischt |
| **Invert Color** | `Factor = 1.000`, kehrt die Maske um, sodass das Metall erhaben nach außen gedrückt wird |
| **Vector Displacement** | `Object Space`, `Midlevel = 0.000`, `Scale = 0.0002` bis `0.001` (verbunden mit *Material Output → Displacement*) |
| **Subdivision Surface (Modifier)** | `Catmull-Clark`, `Levels Viewport = 8` (manuell erhöht), `Render = 2` |

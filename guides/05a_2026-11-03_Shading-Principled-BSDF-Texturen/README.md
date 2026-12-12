# Blender 5.2 – Teil 5a: Materialien, Principled BSDF, Prozedurale Texturen & Mix Shader

- **Quelle:** `D:\BlenderVids\Video_2026-11-03_15-48-16.mp4`
- **Videodauer:** `02:21:14` (inkl. organisatorischem Einstieg bis `[00:10:03]` und ca. 23 Minuten Pause von `[01:24:42]` bis `[01:47:38]`)
- **Erkannte Software-Version:** **Blender 5.2.0 LTS** (Fortsetzung von `uebung-001.blend`)
- **Ziel des Teils:** Den **Shading-Workspace** und den **Principled BSDF** nach dem PBR-Prinzip (*Physically Based Rendering*) beherrschen – von Metall, Kunststoff und Milchglas (*Transmission* + *Coat*) über *Subsurface Scattering*, *Emission*, *Sheen* und *Thin Film* bis hin zu Mehrfach-Materialien (*Assign*), einer sauber topologisierten Quad-Kugel (*Subdivision Surface* + *Cast*) sowie prozeduralen Texturen (*Noise*, *Voronoi*, *Gabor Texture*) und dem **Mix Shader**.

> [!NOTE]
> **Einordnung im Kurs:** Von `[00:00:00]` bis `[00:10:03]` gibt es organisatorische Hinweise zu Ilias und Abgabeterminen sowie einen kurzen Rückblick auf die Modeling-Spezialthemen (*Sculpting*, *Curves*, *SDF/Voxel*). Von `[01:24:42]` bis `[01:47:38]` ist ca. 23 Minuten Pause. Vor der Pause werden die grundlegenden Kanäle des *Principled BSDF* und die Material-Slots erläutert; nach der Pause folgt der Aufbau komplexerer prozeduraler Shader-Bäume inklusive kurzem Ausflug ins *UV Editing*.

---

## Inhaltsverzeichnis

1. [Shading-Workspace & PBR / Principled BSDF Grundlagen (`[00:10:53]`)](#1-shading-workspace--pbr--principled-bsdf-grundlagen-001053)
2. [Eigenes Objekt duplizieren, Kunststoff & IOR verstehen (`[00:18:38]`)](#2-eigenes-objekt-duplizieren-kunststoff--ior-verstehen-001838)
3. [Alpha, Thin Wall, Transmission (Milchglas) & Coat (Klarlack) (`[00:25:38]`)](#3-alpha-thin-wall-transmission-milchglas--coat-klarlack-002538)
4. [Specular, Anisotropy & Material-Slots / Fake User (`[00:36:52]`)](#4-specular-anisotropy--material-slots--fake-user-003652)
5. [Subsurface Scattering (SSS) & Spot-Licht-Test (`[00:44:35]`)](#5-subsurface-scattering-sss--spot-licht-test-004435)
6. [Emission, Spezial-Shader & Noise Texture mit Math-Node (`[00:59:05]`)](#6-emission-spezial-shader--noise-texture-mit-math-node-005905)
7. [Mehrere Material-Slots auf einem Objekt zuweisen (`Assign`) (`[01:11:22]`)](#7-mehrere-material-slots-auf-einem-objekt-zuweisen-assign-011122)
8. [Sheen (Stoffe/Samt) & Thin Film (Seifenblase/Ölfilm) (`[01:16:19]`)](#8-sheen-stoffesamt--thin-film-seifenblaseölfilm-011619)
9. [Nach der Pause: Saubere Quad-Kugel aus Cube (`Subdivision + Cast`) (`[01:47:38]`)](#9-nach-der-pause-saubere-quad-kugel-aus-cube-subdivision--cast-014738)
10. [Prozedurale Texturen, Texture Coordinate, Mapping & UV Editing (`[01:57:17]`)](#10-prozedurale-texturen-texture-coordinate-mapping--uv-editing-015717)
11. [Komplexer Shader-Tree: Gabor Texture, Brightness/Contrast & Mix Shader (`[02:13:10]`)](#11-komplexer-shader-tree-gabor-texture-brightnesscontrast--mix-shader-021310)
12. [Shortcut- & Parameter-Cheat-Sheet](#12-shortcut---parameter-cheat-sheet)

---

## 1. Shading-Workspace & PBR / Principled BSDF Grundlagen (`[00:10:53]`)

Um Oberflächen wie grünes, leicht spiegelndes Metall zu gestalten, wechselst du in der obersten Menüleiste per `Linksklick` auf den Workspace-Reiter **Shading** (`[00:11:47]`):

- **3D-Viewport (oben) & Shader-Modus wählen:** Oben siehst du den 3D-Viewport. Standardmäßig ist rechts oben im Viewport-Header **Material Preview** (3. Kugel-Icon, nutzt ein neutrales Vorschau-HDRI ohne echte Szenenlichter) aktiv. Zum realistischen Beurteilen von Licht, Brechung, SSS und Schatten klickst du rechts daneben auf **Rendered** (4. Kugel-Icon bzw. `Z → Rendered`) und stellst in **Properties → Render Properties** (Kamera-/Monitor-Icon) sicher, dass **Render Engine: Cycles** gewählt ist (`[00:12:06]`–`[00:12:11]`).
- **Shader Editor (unten) & Auswahl:** Unten liegt der **Shader Editor** (Header-Dropdown auf **Object**), der wie *Geometry Nodes* node-basiert arbeitet (`[00:11:19]`–`[00:11:39]`). Sobald du im 3D-Viewport oder *Outliner* per `Linksklick` ein Objekt mit Material auswählst (z. B. `Sculpting` oder eine Lochstrebe), erscheinen dort der **Principled BSDF** (`BSDF`-Ausgang verbunden mit **Material Output → `Surface`**).
- **Objekt-Ebene vs. Material-Ebene (`[00:12:25]`–`[00:13:11]`):** Rechts in **Properties → Material Properties** (rotes Kugel-Icon) verwaltest du die Material-Slots des *ausgewählten Objekts*; im *Shader Editor* unten bearbeitest du die Nodes des *jeweiligen Materials* selbst.

![Shading-Workspace Überblick](screenshots/01_shading_workspace_ueberblick.jpg)

### Das PBR-Prinzip und die Basiskanäle (`[00:13:51]`)

Blenders Standard-Shader **Principled BSDF** (im *Shader Editor* unten) basiert auf **PBR (*Physically Based Rendering*)**, wie es auch in Game Engines und anderer 3D-Software Standard ist (`[00:14:01]`–`[00:15:19]`):

1. **Base Color (`[00:16:35]`):** `Linksklick` auf das Farbfeld neben `Base Color`, um die Grundfarbe der Oberfläche festzulegen (z. B. Kupfer-/Grünton).
2. **Metallic (`0.000` bis `1.000`, `[00:16:46]`):** Steuert am Slider direkt unter `Base Color`, ob das Material *dielektrisch* (Nicht-Leiter wie Kunststoff/Holz = `0.000`) oder *metallisch* (Leiter = `1.000`) reagiert. Physikalisch gibt es nur `0` oder `1`, der Slider erlaubt aber künstlerische Zwischenwerte (`[00:16:56]`–`[00:17:52]`).
3. **Roughness (`0.000` bis `1.000`, `[00:17:53]`):** Steuert am Slider unter `Metallic` die Rauheit bzw. Mattigkeit. Bei `0.000` spiegelt ein Metall mit `Metallic = 1.000` extrem scharf (poliert); höhere Werte machen die Reflexionen weich und matt (`[00:18:10]`–`[00:18:32]`).

![Principled BSDF mit Metallic und Roughness](screenshots/02_principled_bsdf_metallic_roughness.jpg)

---

## 2. Eigenes Objekt duplizieren, Kunststoff & IOR verstehen (`[00:18:38]`)

Manche Objekte in der Szene (z. B. die Lochstreben aus *Geometry Nodes*) erhalten ihr `Material.001` direkt aus dem Geometry-Nodes-Tree (`[00:19:21]`–`[00:19:43]`). Um für Tests unabhängig verschiedene Materialien zu vergleichen:

1. `[00:21:20]` Im **3D-Viewport** (*Object Mode*) die grüne Lochstrebe (`Geometry Nodes`) per `Linksklick` auswählen, mit **`Shift + D`** duplizieren, Taste **`X`** drücken, die Kopie (`Geometry Nodes.001`) entlang der X-Achse verschieben, per `Linksklick` absetzen und bei Bedarf mit **`R` → Maus → `Linksklick`** leicht ausrichten (`[00:21:20]`–`[00:21:45]`).
2. `[00:21:46]` Rechts in **Properties → Modifiers** (blaues Schraubenschlüssel-Icon) die generierenden Modifier von oben nach unten anwenden (erst **`Geometry Nodes`**, dann **`Weighted Normal`**: jeweils Pfeil **`v` → `Apply`** oder Maus darüber halten und **`Strg + A`**). Anschließend in **Properties → Material Properties** (rotes Kugel-Icon) bzw. im Header des **Shader Editors** das geerbte Material per **`X`** lösen und auf **`+ New`** (*New Material*) klicken – es entsteht ein eigener Slot (`Slot 1` mit **`Material`**), sodass Änderungen nicht mehr die übrigen Streben beeinflussen (`[00:22:36]`–`[00:22:47]`).
3. `[00:23:10]` Im **Shader Editor** am **Principled BSDF** (`BSDF` → `Material Output → Surface`) für **Kunststoff** den Slider **Metallic = `0.000`** belassen, das Farbfeld **Base Color** anklicken und ein warmes Lachs-/Rot wählen sowie **Roughness** auf **`0.203`** stellen (`[00:23:20]`–`[00:24:08]`). *Ergebnis:* Glänzender, nicht-metallischer Kunststoff mit weißen Glanzlichtern an den Lochkanten.

![Dupliziertes Objekt mit neuem Kunststoff-Material](screenshots/03_kunststoff_material_new_slot.jpg)

### Index of Refraction (`IOR`, `[00:24:16]`)

Der Slider **IOR** direkt unter `Roughness` im **Principled BSDF** (Standard `1.500`) legt fest, wie stark Licht beim Eindringen bzw. Durchdringen des Materials gebrochen wird (z. B. Wasser/PETG ca. `1.33`, Glas ca. `1.50`, Diamant ca. `2.4–2.7`, `[00:24:25]`–`[00:25:19]`). Bei komplett undurchsichtigen Materialien fällt er kaum auf, wird aber bei transparenten/brechenden Materialien entscheidend (`[00:25:23]`–`[00:25:35]`).

---

## 3. Alpha, Thin Wall, Transmission (Milchglas) & Coat (Klarlack) (`[00:25:38]`)

### Alpha & Thin Wall (`[00:25:38]`–`[00:27:25]`)

- **Alpha (`0.000` – `1.000`, `[00:25:40]`):** Der Slider direkt unter `IOR` im **Principled BSDF** blendet das Objekt rein geometrisch ein oder aus – *ohne* Lichtbrechung (IOR). Ideal für flache Karten, Blätter oder Aufkleber, aber nicht für echtes Glas (`[00:25:56]`–`[00:26:30]`).
- **Thin Wall (Checkbox direkt unter `Alpha`, `[00:26:36]`):** Optimiert die Berechnung für extrem dünne Geometrien wie ein einzelnes Blatt Papier oder eine Karte ohne echtes Volumen (`[00:26:45]`–`[00:27:09]`).

### Diffuse Roughness & Transmission (Glas / Milchglas, `[00:27:34]`–`[00:33:50]`)

1. `[00:28:45]` Im **Shader Editor** am **Principled BSDF** (von `Geometry Nodes.001` / `Material`) per `Linksklick` den Unterbereich **`> Transmission`** aufklappen und den Slider **Weight** auf **`1.000`** setzen (`[00:29:15]`). *(Im 3D-Viewport muss **Rendered** mit **Cycles** aktiv sein, um Lichtbrechung physikalisch zu sehen.)*
2. `[00:29:31]` Oben im **Principled BSDF** den Wert **IOR** testen: Bei **`1.000`** ist das Objekt fast unsichtbar; bei **`1.500`** (Glas) treten Kanten und Lichtbrechungen deutlich hervor, extreme IOR-Werte lassen das Material fast undurchsichtig spiegeln (`[00:29:33]`–`[00:30:39]`).
3. `[00:30:42]`–`[00:32:30]` Oben am Node den Haupt-Slider **Roughness** auf **`0.205`** erhöhen. *Ergebnis:* Der Hintergrund (z. B. die grüne Strebe darunter) verschwimmt zu einer **Milchglas-Optik**. *(Wichtig: `> Diffuse → Roughness` darunter bleibt auf `0.000` – es beeinflusst nur den diffusen Anteil, nicht die Transmissions-Streuung, `[00:31:08]`–`[00:31:40]`.)*

![Transmission mit IOR 1.5 und Roughness für Milchglas](screenshots/04_transmission_milchglas_ior.jpg)

### Coat (Klarlack-Schicht über dem Material, `[00:33:52]`)

Um das raue Milchglas (oder später ein mattes Metall) außen wieder hochglänzend wie lackiert wirken zu lassen:

1. `[00:33:52]` Im **Shader Editor** am **Principled BSDF** den Bereich **`> Coat`** aufklappen und **Coat → Weight** auf **`1.000`** stellen (`[00:34:02]`).
2. `[00:34:16]` **Coat → Roughness** nahe **`0.000`** belassen: Der **Coat** legt eine zusätzliche, durchsichtige Klarlack-Schicht oben auf das Grundmaterial – die Außenseite spiegelt jetzt glatt, während das Innere milchig bleibt (`[00:34:31]`–`[00:34:58]`).
3. `[00:35:04]`–`[00:36:49]` Auf **Coat → IOR** klicken, **`1.333` + `Enter`** eingeben (Kunststofflack) und das Farbfeld **Coat → Tint** anklicken → unter **Hex** **`#FFCF77FF`** (warmes Gelb/Orange) einstellen. *Ergebnis:* Der Lack bricht und tönt das Licht lasierend warm, ohne die Grundfarbe komplett abzudecken (`[00:36:14]`–`[00:36:49]`).

![Coat Klarlack mit eigenem IOR und Tint](screenshots/05_coat_klarlack_und_tint.jpg)

---

## 4. Specular, Anisotropy & Material-Slots / Fake User (`[00:36:52]`)

### Specular & Anisotropy (`[00:36:52]`–`[00:42:32]`)

Wähle im **3D-Viewport** (oder *Outliner*) wieder ein Objekt mit dem grünen Metall (`Geometry Nodes` / `Material.001`) per `Linksklick` aus und klappe im **Shader Editor** am **Principled BSDF** den Bereich **`> Specular`** auf:

- **Specular (`[00:37:01]`):** Steuert Glanzlichter (*Specular Highlights*) auf Kanten – genau dafür sorgen vorher modellierte Bevels an den Lochstreben (`[00:37:13]`–`[00:37:32]`). Über das Verteilungs-Dropdown (**`Multiscatter GGX`**) steuerst du **IOR Level** (Standard `0.500`) und das Farbfeld **Tint** (physikalisch korrekt bleiben Glanzlichter bei Nicht-Metallen weiß; nur Metalle färben ihre Reflexionen ein, `[00:39:05]`–`[00:39:44]`).
- **Anisotropic (`Anisotropy` & `Anisotropic Rotation`, `[00:40:04]`–`[00:41:55]`):** Am selben Block ziehst du **Anisotropy** hoch auf **`0.971`** (optional über `Anisotropic Rotation` drehen). *Ergebnis:* Lichtreflexe ziehen sich gerichtet in die Länge – typisch für **gebürstetes Metall** oder geschliffene Topfböden (`[00:40:44]`–`[00:41:38]`).

![Anisotropic-Effekt am gebürsteten Metall](screenshots/06_anisotropic_metall_schliff.jpg)

### Material-Slots sauber verwalten & Fake User (`[00:42:39]`–`[00:44:35]`)

In **Properties → Material Properties** (rotes Kugel-Icon rechts) bzw. im Header des **Shader Editors** (`Slot 1 | Materialname | Schild | Kopie | X`):

- **Slot hinzufügen (`+`) / entfernen (`-`) vs. Material lösen (`X`) (`[00:43:12]`–`[00:43:35]`):** Das **`+`** / **`-`** rechts neben der Slot-Liste fügt einen Slot hinzu bzw. löscht den gesamten Slot am aktiven Objekt; ein `Linksklick` auf das **`X`** (*Unlink data-block*) direkt rechts neben dem Materialnamen entfernt nur das Material aus dem Slot, behält den leeren Slot aber bei.
- **Fake User (Schild-Symbol, `[00:43:46]`–`[00:44:30]`):** Materialien ohne zugewiesenes Objekt (`0` Nutzer) räumt Blender beim Speichern/Neustart automatisch auf (löscht sie). Ein `Linksklick` auf das **Schild-Symbol (*Fake User*)** direkt rechts neben dem Materialnamen aktiviert den Schutz, sodass das Material auch ungenutzt in der `.blend`-Datei erhalten bleibt.

![Material-Slot-Verwaltung und Fake User](screenshots/07_fake_user_und_material_slot.jpg)

---

## 5. Subsurface Scattering (SSS) & Spot-Licht-Test (`[00:44:35]`)

Für Materialien, bei denen Licht in die Oberfläche eindringt und im Inneren gestreut wird (z. B. **Haut**, **Milch**, **Wachs**, `[00:45:50]`–`[00:46:58]`, `[00:52:57]`):

1. `[00:42:44]` / `[00:44:50]` Im **3D-Viewport** (*Object Mode*) die originale Strebe (`Geometry Nodes`) per `Linksklick` wählen, mit **`Shift + D` → `X`** daneben duplizieren (`Geometry Nodes.002` / Mesh `Plane.004`), in **Properties → Modifiers** die Modifier (`Geometry Nodes`, `Weighted Normal`) per `Strg + A` anwenden und in **Material Properties** per **`X`** + **`+ New`** ein neues weißes Material (**`Material.002`**, `Base Color`: Weiß, `Metallic: 0.000`, `Roughness: 0.500`) anlegen. Oben rechts im Viewport bleibt **Rendered (Cycles)** aktiv (`[00:47:16]`–`[00:47:58]`).
2. `[00:45:00]` Im **Shader Editor** am **Principled BSDF** den Bereich **`> Subsurface`** per `Linksklick` aufklappen und **Weight** auf **`1.000`** setzen (`[00:45:05]`).
3. `[00:48:06]` **Wichtige SSS-Parameter** im aufgeklappten **`Subsurface`**-Bereich einstellen:
   - **Method:** Dropdown auf **`Random Walk (Skin)`** umstellen (`[00:48:14]`–`[00:48:17]`).
   - **Radius (R / G / B):** Steuert die Eindringtiefe pro Farbkanal (Standard `1.0 / 0.2 / 0.1` lässt rotes Licht am tiefsten eindringen → typisch rötliches Durchscheinen bei Haut, `[00:48:22]`–`[00:48:52]`; durch Vertauschen auf Blau wird der Streueffekt bläulich, `[00:52:22]`–`[00:52:35]`).
   - **Scale (`[00:55:24]`–`[00:56:51]`):** Skaliert die effektive Eindringtiefe passend zur realen Objektgröße (zu kleine Werte zeigen kaum Farbe und erhöhen die Renderzeit unnötig).
   - **IOR & Anisotropy (`[00:53:54]`–`[00:55:23]`):** Eigener Brechungsindex (z. B. `1.5`) und Richtungsabhängigkeit der internen Streuung.
4. `[00:48:56]`–`[00:51:31]` **Licht-Test von unten:** Im **3D-Viewport** (*Object Mode*) mit **`Shift + A → Light → Spot`** ein zusätzliches Spot-Licht einfügen (bzw. ein *Point*-Licht in **Properties → Light (grünes Licht-Icon)** auf **Spot** umstellen), mit **`R` → `X` → `180` → `Enter`** nach oben drehen und mit **`G` → `Z`** direkt unter die weiße Strebe (`Geometry Nodes.002`) schieben. In **Properties → Light** Öffnungswinkel (*Spot Size*) und Stärke (*Power*) so anpassen, dass der Lichtkegel gezielt die Unterseite trifft. *Ergebnis:* An der weißen Oberseite leuchtet das durchdringende Licht sofort warm rosa/orange durch die dünneren Lochränder (`[00:51:46]`–`[00:52:17]`).

![Subsurface Scattering mit Spot-Licht von unten](screenshots/08_subsurface_scattering_spot_light.jpg)

---

## 6. Emission, Spezial-Shader & Noise Texture mit Math-Node (`[00:59:05]`)

### Emission im Principled BSDF vs. dedizierter Emission-Shader (`[00:59:42]`–`[01:06:34]`)

1. `[00:59:50]` Im **3D-Viewport** (*Object Mode*) mit **`Shift + A → Mesh → Cone`** einen Kegel erstellen, per **`G`** frei neben den Streben platzieren und rechts in **Material Properties** (oder im *Shader Editor*-Header) auf **`+ New`** klicken → **`Material.004`** (`[01:01:06]`). *(Nebenbei: An der dünnen Kegelspitze sieht man SSS ebenfalls besonders deutlich, `[01:00:42]`–`[01:01:04]`.)*
2. `[01:01:16]` Im **Shader Editor** am **Principled BSDF** den Bereich **`> Emission`** aufklappen, das Farbfeld **Color** auf leuchtendes Grün/Cyan stellen und **Strength** auf **`55.900`** setzen (`[01:01:36]`–`[01:02:01]`). *Ergebnis:* Der Kegel überstrahlt weißlich-grün und beleuchtet die Umgebung selbst.
   - *Praxis-Tipp (`[01:02:51]`–`[01:03:59]`):* Für klassische Szenenbeleuchtung bleiben echte *Light*-Objekte besser steuerbar; *Emission* eignet sich ideal für selbstleuchtende Bauteile wie ein **Handy-Display** (Bildtextur in `Emission → Color` stecken).
3. `[01:04:53]`–`[01:06:17]` Wenn ein Objekt *nur* leuchten soll (ohne Reflexionen/Roughness): Im **Shader Editor** den **Principled BSDF** per `Linksklick` markieren, mit **`X` / `Entf`** löschen, per **`Shift + A → Shader → Emission`** den schlanken **Emission**-Shader hinzufügen und seinen Ausgang **`Emission`** per Drag-and-Drop in **`Material Output → Surface`** stecken (im selben Menü liegen auch *Metallic BSDF*, *Glossy BSDF*, *Glass BSDF*, *Refraction BSDF* und *Ray Portal*, `[01:05:05]`–`[01:05:18]`).

![Emission am neuen Kegel-Objekt](screenshots/09_emission_kegel_principled.jpg)

### Prozedurale Steuerung mit Noise Texture & Math-Node (`[01:06:40]`–`[01:11:22]`)

1. `[01:07:18]` Im **Shader Editor** mit **`Shift + A → Texture → Noise Texture`** eine prozedurale Rauschtextur links neben dem *Emission*-Node einfügen und im zweiten Dropdown des Nodes (unter `3D`) von *FBM* auf **`Multifractal`** umstellen, da dies kontrastreichere Flecken für die Beleuchtung liefert (`[01:08:25]`–`[01:08:51]`).
2. `[01:07:23]`–`[01:08:13]` Den Ausgang **`Noise Texture → Color`** in **`Emission → Color`** und den Ausgang **`Noise Texture → Factor`** in **`Emission → Strength`** ziehen. Parameter wie **Scale** (`5.000` → **`19.800`**), **Detail** (`2.000` → **`3.400`**), **Roughness** (`0.500` → **`0.364`**), **Lacunarity** (`2.000`) und **Distortion** (`0.000`) formen das bunte Leuchtmuster (`[01:08:55]`–`[01:09:44]`).

![Emission Shader mit Noise Texture Multifractal](screenshots/10_emission_shader_noise_texture.jpg)

3. `[01:10:10]` Um die Grundhelligkeit anzuheben (da `Factor` nur Werte zwischen `0` und `1` liefert), per **`Shift + A → Utilities → Math`** einen **Math-Node** (Standard-Operation **`Add`**) hinzufügen und direkt auf das Verbindungskabel zwischen `Noise Texture → Factor` und `Emission → Strength` absetzen (`Noise Texture → Factor` steckt im oberen **`Value`**, **`Add → Value`** geht in `Emission → Strength`). Den unteren **`Value`** auf **`0.500`** stellen (`[01:10:15]`–`[01:11:05]`). *Ergebnis:* Auch die vorher dunklen Bereiche leuchten mindestens mit Stärke `0.500`.

![Math-Node Add zwischen Noise Texture und Emission Strength](screenshots/11_noise_math_node_strength.jpg)

---

## 7. Mehrere Material-Slots auf einem Objekt zuweisen (`Assign`) (`[01:11:22]`)

Du kannst demselben Mesh ohne Zerschneiden mehrere Materialien zuweisen:

1. `[01:11:31]` Im **3D-Viewport** den Kegel (`Cone`) per `Linksklick` auswählen, mit **`Tab`** in den **Edit Mode** wechseln und mit Taste **`3`** auf **Face Select** (*Flächenauswahl*) umschalten.
2. `[01:11:39]` Ansicht per `Mittelklick` leicht von unten kippen und das einzelne untere runde **Face** (Bodenfläche) per `Linksklick` markieren.
3. `[01:11:59]` Rechts in **Properties → Material Properties** (rotes Kugel-Icon) auf das **`+`** rechts neben der Slot-Liste klicken (erzeugt einen **zweiten Material-Slot**), darunter über das Material-Dropdown das Leuchtmaterial (**`Material.004`**) auswählen und bei noch markierter Bodenfläche auf den Button **Assign** klicken (dieser erscheint erst im *Edit Mode*, `[01:12:10]`–`[01:12:16]`).
4. `[01:12:38]` Im **3D-Viewport** (*Edit Mode*) mit **`Strg + I`** (*Select → Invert*) die Auswahl umkehren, sodass nun alle Seitenflächen des Kegelmantels markiert sind. In **Material Properties** oben **Slot 1** anklicken, dort über das Dropdown das grüne Metall (**`Material.001`**) wählen und erneut auf **Assign** klicken (`[01:13:41]`–`[01:14:53]`). Anschließend mit **`Tab`** zurück in den **Object Mode** (optional `Rechtsklick → Shade Auto Smooth`). *Ergebnis:* Nur die Kegelunterseite leuchtet, während der Mantel grün metallisch reflektiert (`[01:14:59]`–`[01:15:15]`).

![Mehrere Material-Slots per Assign auf dem Kegel](screenshots/12_mehrere_material_slots_assign.jpg)

---

## 8. Sheen (Stoffe/Samt) & Thin Film (Seifenblase/Ölfilm) (`[01:16:19]`)

### Sheen (`[01:17:04]`–`[01:21:00]`)

- Im **3D-Viewport** (*Object Mode*) das organische Objekt (`Sculpting`) per `Linksklick` wählen, mit **`Shift + D` → `X`** daneben duplizieren (`Sculpting.001`) und in **Material Properties** / im **Shader Editor** über das **New-Material/Kopie-Icon** (zwei Blätter neben dem Materialnamen) ein eigenes Material **`Material.003`** anlegen.
- Im **Shader Editor** am **Principled BSDF** den Bereich **`> Sheen`** aufklappen und einstellen (`[01:17:51]`–`[01:18:12]`): **Weight = `1.000`**, **Roughness = `0.584`** und im Farbfeld **Tint** ein helles Grün wählen.
- **Effekt (`[01:17:20]`–`[01:19:20]`):** Erzeugt eine samt-/seideartige Aufhellung an den Rändern der Silhouette (Streiflichtwinkel), ideal für Textilien/Stoffe – und lässt sich natürlich auch mit *Coat* kombinieren (`[01:20:08]`–`[01:20:54]`).

![Sheen-Einstellungen für samtartige Randaufhellung](screenshots/13_sheen_samt_effekt.jpg)

### Thin Film (`[01:21:12]`–`[01:24:20]`)

- Ein weiteres Duplikat (`Sculpting.002`) per `Shift + D` anlegen, wieder über das Kopier-Icon ein eigenes Material (**`Material.005`**) erstellen und im **Shader Editor** am **Principled BSDF** oben **Roughness = `0.000`** und **IOR = `1.05`**–`1.50` sowie unter **`> Transmission`** den Wert **Weight = `1.000`** setzen (`[01:21:43]`–`[01:22:48]`).
- Darunter **`> Thin Film`** aufklappen und **Thickness** auf **`199 nm`** sowie **Thin Film → IOR** auf **`1.500`** einstellen (`[01:21:29]`–`[01:24:11]`): *Ergebnis:* Es entsteht das typische regenbogenartige Schillern wie bei **Seifenblasen** oder einem dünnen **Ölfilm auf Wasser** (`[01:22:53]`–`[01:23:25]`).

![Thin Film kombiniert mit Transmission für Seifenblasen-Optik](screenshots/14_thin_film_seifenblase.jpg)

---

## 9. Nach der Pause: Saubere Quad-Kugel aus Cube (`Subdivision + Cast`) (`[01:47:38]`)

Nach der Pause (`[01:24:42]`–`[01:47:38]`) startet der Aufbau komplexerer prozeduraler Shader. Um unschöne Shading-Artefakte an den spitzen Dreiecks-Polen einer normalen *UV Sphere* (oder *Cone*) zu vermeiden (`[01:49:35]`–`[01:50:02]`):

1. `[01:48:57]` Im **3D-Viewport** (*Object Mode*) mit **`Shift + A → Mesh → Cube`** einen einfachen Würfel anlegen, mit **`G`** positionieren und mit **`S`** auf ca. `2 cm` Zielgröße verkleinern.
2. `[01:50:08]` Rechts in **Properties → Modifiers** (blaues Schraubenschlüssel-Icon) auf **`Add Modifier → Generate → Subdivision Surface`** klicken: **`Catmull-Clark`**, **`Levels Viewport: 4`**, **`Render: 2`**, **`Optimal Display`** aktiv (`[01:50:43]`–`[01:51:04]`). *Ergebnis:* Ein reines **Quad-Netz**, das aber zunächst noch leicht würfelförmig abgerundet ist.
3. `[01:54:53]` Darunter **`Add Modifier → Deform → Cast`** hinzufügen:
   - **Shape:** `Sphere`
   - **Axis:** `X`, `Y`, `Z` alle aktiviert (blau)
   - **Factor:** **`0.50`** (später in Abschnitt 11 auf **`0.70`** erhöht, `[01:55:18]` / `[02:17:20]`)
   - **Size from Radius** anhaken und **`Radius: 0 cm`** (später `1.1 cm`, `Size: 0.00`) setzen, damit der exakte Durchmesser erhalten bleibt (`[01:55:32]`–`[01:56:10]`).
4. `[01:57:04]` Im **3D-Viewport** (*Object Mode*) bei ausgewähltem `Cube` **`Rechtsklick → Shade Auto Smooth`** wählen (ergänzt in Blender 5.2 den Modifier **`Smooth by Angle`** mit **`Angle: 30°`**). *Ergebnis:* Eine komplett glatte, gleichmäßige Quad-Kugel ohne eingekniffene Pol-Dreiecke (`[01:56:33]`–`[01:57:08]`).

![Saubere Quad-Kugel aus Cube mit Subdivision Surface und Cast](screenshots/15_quad_kugel_subd_und_cast.jpg)

---

## 10. Prozedurale Texturen, Texture Coordinate, Mapping & UV Editing (`[01:57:17]`)

### Prozedurale Textur-Generatoren (`[01:57:55]`–`[02:01:30]`)

Im **Shader Editor** (bei ausgewähltem `Cube` auf **`+ New`** klicken → **`Material.006`**) stehen neben Bildtexturen zahlreiche **prozedurale Generatoren** bereit: *Checker Texture* (Schachbrett), *Magic*, *Noise*, *Voronoi*, *Wave*, *White Noise* und *Sky* (`[01:58:11]`–`[01:59:17]`).

- Per **`Shift + A → Texture → Voronoi Texture`** einfügen und den Ausgang **`Voronoi Texture → Color`** per Drag-and-Drop in **`Principled BSDF → Base Color`** verbinden (`3D` für statische Objekte, `4D` für animierte Muster, `[01:59:46]`–`[01:59:53]`):
  - **Color → Base Color:** Erzeugt bunte Zellen auf der Kugel.
  - **Feature & Distanz-Metrik:** Im zweiten Dropdown **`F1`**, im dritten Dropdown statt `Euclidean` auf **`Manhattan`** umstellen und die Checkbox **`Normalize`** aktiviert lassen (`[02:00:29]`–`[02:00:42]`).
  - **Skalierung & Zufall:** z. B. **`Scale: 8.100`**, **`Detail: 13.000`** (später `0.000`), **`Roughness: 0.500`**, **`Lacunarity: 2.000`** und **`Randomness: 1.000`** (bei **`0.000`** ordnen sich die Zellen streng regelmäßig an, `[02:01:08]`–`[02:01:21]`).

![Voronoi Texture mit Manhattan-Distanz auf der Kugel](screenshots/16_voronoi_texture_manhattan.jpg)

### Das Koordinaten-Problem & Texture Coordinate / Mapping (`[02:01:38]`–`[02:04:40]`)

Bei `Randomness = 0` fällt auf, dass das Muster auf der Kugel verzerrte Ringe bildet – weil die Kugel geometrisch immer noch ein modifizierter **Würfel** ist (`[02:01:46]`–`[02:02:16]`):

1. `[02:02:53]` Im **Shader Editor** links neben der *Voronoi Texture* **`Texture Coordinate`** (`Shift + A → Input → Texture Coordinate`) und **`Mapping`** (`Shift + A → Vector → Mapping`, Dropdown **`Type: Point`**) einfügen (`[02:03:11]`–`[02:03:49]`).
2. `[02:03:53]`–`[02:04:32]` Den Ausgang **`Texture Coordinate → Normal`** in **`Mapping → Vector`** (Eingang) und den Ausgang **`Mapping → Vector`** in **`Voronoi Texture → Vector`** (Eingang) stecken. Über die weiteren Ausgänge von *Texture Coordinate* testest du alternativ die Projektion: **Generated** (Standard, würfelbasiert), **UV** (nutzt die 2D-UV-Map) oder **Object**. *Ergebnis:* Mit `Normal` richten sich die Voronoi-Zellen gleichmäßig an der Kugelkrümmung aus statt an den Würfelkanten.

![Texture Coordinate und Mapping-Node vor Voronoi Texture](screenshots/17_texture_coordinate_mapping_node.jpg)

### Kurzer Ausflug in den UV Editing Workspace (`[02:05:13]`–`[02:12:33]`)

1. `[02:05:13]` Oben in der Workspace-Leiste auf den Reiter **`UV Editing`** wechseln: Links liegt der **UV Editor** (2D-Koordinaten `U` und `V` statt `X/Y`), rechts öffnet sich der **3D-Viewport** direkt im **Edit Mode** (`[02:05:35]`–`[02:06:18]`).
2. `[02:06:21]`–`[02:07:20]` Im rechten **3D-Viewport** (*Edit Mode*) mit Taste **`A`** alle 6 Basis-Faces des Würfels auswählen (`Faces: 6/6`). Im linken **UV Editor** im Header auf **`UV`** klicken und z. B. **`Reset`** (alle Faces deckungsgleich auf `0..1`), **`Sphere Projection`** (`[02:07:31]`), **`Cube Projection`** (`[02:11:30]`) oder **`Unwrap → Angle Based`** (`[02:10:40]`) ausprobieren.
   - *Wichtig (`[02:09:59]`–`[02:10:15]`):* Solange *Subdivision Surface + Cast* nicht angewendet sind, greift die UV-Map auf die 6 Flächen des Basis-Würfels zu; für präzises UV-Mapping müsste der Modifier vorher (auf niedriger Stufe) angewendet werden. Anschließend wieder oben auf den Reiter **`Shading`** zurückwechseln. UV-Mapping wird im nächsten Kursteil vertieft (`[02:11:11]`).

![UV Editing Workspace mit Sphere Projection](screenshots/18_uv_editing_sphere_projection.jpg)

---

## 11. Komplexer Shader-Tree: Gabor Texture, Brightness/Contrast & Mix Shader (`[02:13:10]`)

Zum Abschluss wird die Kugel mit einem zweigeteilten, prozedural gemischten Material versehen:

1. `[02:13:41]` Im **Shader Editor** (`Cube` / `Material.006`) die *Voronoi Texture* per `Linksklick` wählen und mit **`X` / `Entf`** löschen. Per **`Shift + A → Texture → Gabor Texture`** einfügen und bei Bedarf **`Mapping → Vector`** in **`Gabor Texture → Vector`** stecken (im Node-Header **`3D`**; Werte: **`Scale: 4.400`**, **`Frequency: 2.200`**, **`Anisotropy: 0.519`**, `[02:14:09]`–`[02:14:54]`):
   - Die *Gabor Texture* bietet drei Outputs (`Value`, **`Phase`**, `Intensity`) – der **`Phase`**-Ausgang liefert wellenförmige Dünen-/Streifenmuster (`[02:15:23]`–`[02:15:31]`, `[02:16:38]`).
2. `[02:16:40]`–`[02:17:45]` Einen **`Brightness/Contrast`**-Node (`Shift + A → Color → Adjust → Brightness/Contrast`) hinzufügen und zwischenschalten: **`Gabor Texture → Phase`** in **`Brightness/Contrast → Color`** (Eingang) und **`Brightness/Contrast → Color`** (Ausgang) zunächst in **`Principled BSDF → Base Color`** stecken (`Brightn.: -0.300`, `Contrast: 3.100`). *Ergebnis:* Weiche Graustufen verwandeln sich in eine kontraststarke **Schwarz-Weiß-Maske** (in *Properties → Modifiers* steht `Cast` hier auf `Factor: 0.70`, `Radius: 1.1 cm`).

![Gabor Texture Phase-Output mit Brightness/Contrast](screenshots/19_gabor_texture_bright_contrast.jpg)

3. `[02:18:28]`–`[02:20:45]` Jetzt die Schwarz-Weiß-Maske nutzen, um **zwei völlig unterschiedliche Shader** auf demselben Objekt zu kombinieren:
   - Im **Shader Editor** den bisherigen **`Principled BSDF`** per `Linksklick` markieren und mit **`X` / `Entf`** löschen (`[02:19:26]`–`[02:19:28]`).
   - **`Shift + A → Shader → Mix Shader`** hinzufügen (im Gegensatz zum *Add Shader*, der Lichtwerte nur addiert, `[02:18:41]`–`[02:19:01]`) und seinen **`Shader`**-Ausgang in **`Material Output → Surface`** verbinden.
   - Den Ausgang **`Brightness/Contrast → Color`** in **`Mix Shader → Factor`** (oberster Eingang) stecken (`[02:19:09]`–`[02:19:20]`).
   - **`Shift + A → Shader → Metallic BSDF`** (`F82 Tint`, `Roughness: 0.500`, `Anisotropy: 0.000`, `Rotation: 0.000`) hinzufügen und dessen **`BSDF`**-Ausgang in den **oberen `Shader`**-Eingang des *Mix Shader* (gilt für schwarze Maskenbereiche = `0`) verbinden.
   - **`Shift + A → Shader → Emission`** (`Color`: Weiß, `Strength: 1.000`) hinzufügen und dessen **`Emission`**-Ausgang in den **unteren `Shader`**-Eingang des *Mix Shader* (gilt für weiße Maskenbereiche = `1`) verbinden (`[02:19:37]`–`[02:20:20]`). *Ergebnis:* Die Kugel kombiniert matte Metall-Inseln mit leuchtenden weißen Streifenbändern.

![Mix Shader kombiniert Metallic BSDF und Emission anhand der Maske](screenshots/20_mix_shader_zwei_materialien.jpg)

---

## 12. Shortcut- & Parameter-Cheat-Sheet

| Shortcut / Menü / Node | Funktion |
| :--- | :--- |
| **Shading-Workspace** | Zeigt 3D-Viewport (oben) + *Shader Editor* (unten) + *Material Properties* (rechts) |
| **Material-Slot `X` vs. `-`** | `X` löst das Material vom Slot; `-` löscht den gesamten Material-Slot am Objekt |
| **Fake User (Schild-Symbol)** | Schützt ungenutzte Materialien davor, beim Neustart von Blender gelöscht zu werden |
| **Edit Mode → `Assign`** | Weist markierten Faces gezielt einen bestimmten Material-Slot zu (mehrere Materialien pro Mesh) |
| `Ctrl + I` (*Select Invert*) | Kehrt die Face-Auswahl im Edit Mode um (praktisch für den zweiten Material-Slot) |
| **Subdivision + Cast (`Sphere`)** | Erzeugt aus einem *Cube* eine saubere **Quad-Kugel** ohne Dreiecks-Pol-Artefakte |
| **Texture Coordinate + Mapping** | Steuert, *wie* (Generated, Normal, UV, Object) und mit welcher Skalierung/Drehung eine Textur projiziert wird |
| **Brightness/Contrast** | Schärft prozedurale Graustufen-Outputs (z. B. *Gabor Texture → Phase*) zu klaren Schwarz-Weiß-Masken |
| **Mix Shader** | Mischt zwei eigenständige Shader (z. B. *Metallic BSDF* + *Emission*) über einen `Factor` (`0.0` bis `1.0`) |

### Übersicht: Wichtige Kanäle im Principled BSDF & verwendete Nodes

| Bereich / Node | Zentrale Parameter & Wirkung |
| :--- | :--- |
| **Basis (PBR)** | `Base Color`, `Metallic` (`0` = Dielektrikum, `1` = Metall), `Roughness` (`0` = poliert, `1` = matt), `IOR` (`1.500` Standard) |
| **Alpha & Thin Wall** | `Alpha` = reine Transparenz ohne Lichtbrechung; `Thin Wall` = dünne Flächen (z. B. Papier/Karten) |
| **Transmission** | `Weight = 1.0` + `IOR` (`1.500`) = Glas; zusätzliche `Roughness` (`~0.2`) = **Milchglas** |
| **Coat** | `Weight = 1.0`, `Roughness`, `IOR` (`1.333`), `Tint` = zusätzliche Klarlack-Schicht über dem Material |
| **Specular & Anisotropy** | `IOR Level`, `Tint` (bei Metall gefärbt), `Anisotropy` (`~0.97`) = **gebürstetes Metall** |
| **Subsurface (SSS)** | `Weight = 1.0`, `Method` (`Random Walk (Skin)`), `Radius` (R/G/B Eindringtiefe), `Scale`, `IOR` (Haut, Milch, Wachs) |
| **Emission** | `Color`, `Strength` (alternativ schlanker **Emission**-Shader, z. B. mit **Noise Texture** `Multifractal` + **Math** `Add`) |
| **Sheen** | `Weight = 1.0`, `Roughness`, `Tint` = samt-/seideartige Streiflicht-Aufhellung an Konturen |
| **Thin Film** | `Thickness` (in `nm`, z. B. `199 nm`), `IOR` (`1.500`) + *Transmission* = **Seifenblase / Ölfilm** |
| **Texturen (Auswahl)** | **Noise Texture** (`Multifractal`), **Voronoi Texture** (`3D/4D`, `F1`, `Manhattan`), **Gabor Texture** (`Phase`-Output) |

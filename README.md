# Blender 5.2 / 5.3 Kurs-Handbücher (AKGE)

Vollständige, deutschsprachige Schritt-für-Schritt-Dokumentation aller **11 Vorlesungsaufnahmen** (**18 Stunden 39 Minuten 11 Sekunden** Videomaterial) – inklusive **215 verifizierter Screenshots** (mit hochauflösenden Node-Tree-Referenzen), Zeitstempeln (`[HH:MM:SS]`), Shortcut-Cheat-Sheets und vollständigen Transkripten.

> [!TIP]
> Jeder Kursteil liegt als eigener Ordner unter `guides/` mit Datum (`YYYY-MM-DD`) und Thema im Ordnernamen. Darin befindet sich jeweils eine `README.md`, die auf GitHub beim Öffnen des Ordners direkt angezeigt wird.

---

## Inhaltsverzeichnis aller Kursteile

| Teil | Datum | Dauer | Thema & Schwerpunkte | Handbuch & Transkript |
| :--- | :--- | :--- | :--- | :--- |
| **Teil 1** | 06.10.2026 | `01:25:44` | **Grundlagen & Lochstrebe (Basis):** Dimensions vs. Scale (*Apply Scale*), Origin & 3D-Cursor (`Z = 0`), Viewport Clip Start, Bevel (`Strg + B`), *Merge by Distance*, *Mirror*-Modifier (Viertel-Symmetrie mit `K` + `A` + `C`), *Bevel*-Modifier via *Edge Weight*. | [Handbuch](guides/01_2026-10-06_Grundlagen-Lochstrebe-Mirror-Bevel/README.md) · [Transkript](guides/01_2026-10-06_Grundlagen-Lochstrebe-Mirror-Bevel/transcript.txt) |
| **Teil 2a** | 13.10.2026 | `00:18:57` | **Erstes Loch modellieren:** 16-Vertex-Zylinder einpassen, *Loop Cut*, *Vertex Slide* (`Shift + V`), *Vertex Snapping* (`Shift + Tab`), *Merge by Distance*, Flächen schließen (`F`), invertierte Normals korrigieren (`Shift + N`), Aufräumen mit `M → L` (*At Last*). | [Handbuch](guides/02a_2026-10-13_Erstes-Loch-Snapping-Normals/README.md) · [Transkript](guides/02a_2026-10-13_Erstes-Loch-Snapping-Normals/transcript.txt) |
| **Teil 2b** | 13.10.2026 | `01:57:31` | **Subdivision Surface, Normals & Boolean-Workflow:** *Mean Crease*, *Backface Culling*, *NGons vs. Quads*, *Transform Orientations* (`,`), Loch-Methode 2 (*Bevel Weight 0,70*, *Clamp Overlap*, *Limited Dissolve*), Loch-Methode 3 (*Boolean Difference* vor *Mirror*, Solver *Exact*), Skalieren mit `S + Shift + Z` & *Active*-Snapping, Kanten-Bevel. | [Handbuch](guides/02b_2026-10-13_Subdivision-Surface-Normals-Boolean/README.md) · [Transkript](guides/02b_2026-10-13_Subdivision-Surface-Normals-Boolean/transcript.txt) |
| **Teil 3a** | 20.10.2026 | `01:28:08` | **Geometry Nodes – Einstieg & Parametrischer Halbring:** Geometry-Nodes-Workspace, Socket-Farben, *Mesh Bevel*-Test, Halbring aus `Cylinder` & `Cube` per `Mesh Boolean` (`Manifold`), `Group Input`-Parameter inkl. cm-Umrechnung (`/ 100`), prozentuale Lochberechnung, Duplizieren mit `Rotation Z = 180°` & Node-Tree-Referenz. | [Handbuch](guides/03a_2026-10-20_Geometry-Nodes-Einstieg-Halbring/README.md) · [Transkript](guides/03a_2026-10-20_Geometry-Nodes-Einstieg-Halbring/transcript.txt) |
| **Teil 3b** | 20.10.2026 | `01:26:23` | **Geometry Nodes – Node Groups, Array & Bevel:** Node Groups (`Strg + G`: `Outer Parts` & `Inner Part`), `Array`-Node (`Count = Holes - 1`, Zentrierungs-Formel), `Mesh Boolean (Union)` + `Merge by Distance` (`0.01 cm`), `Smooth by Angle`, winkelselektiver `Mesh Bevel` (`Edge Angle` > `30°`), `Set Material` & Node-Tree-Referenz. | [Handbuch](guides/03b_2026-10-20_Geometry-Nodes-Node-Groups-Array-Bevel/README.md) · [Transkript](guides/03b_2026-10-20_Geometry-Nodes-Node-Groups-Array-Bevel/transcript.txt) |
| **Teil 4** | 27.10.2026 | `03:10:28` | **Geometry-Nodes-Fix, SDF/Voxel, Curves & Sculpting:** Innen-Faces per `Delete Geometry` (`Normal Selection`) entfernen, `Realize Instances`, `WeightedNormal`-Modifier, SDF/Voxel-Modeling (`Mesh to SDF Grid`, `SDF Grid Boolean` & `Fillet`), Bézier-Curves (`Extrude`, `Bevel`), Sculpting (`Multiresolution`, `Dyntopo`, `Remesh`). | [Handbuch](guides/04_2026-10-27_Geometry-Nodes-Fix-SDF-Curves-Sculpting/README.md) · [Transkript](guides/04_2026-10-27_Geometry-Nodes-Fix-SDF-Curves-Sculpting/transcript.txt) |
| **Teil 5a** | 03.11.2026 | `02:21:14` | **Shading & Principled BSDF:** PBR-Grundlagen (*Metallic*, *Roughness*, *IOR*, *Transmission*/Milchglas, *Coat*, *Anisotropy*, *Subsurface Scattering*, *Emission*, *Sheen*, *Thin Film*), Material-Slots & *Fake User*, Quad-Kugel (`Subdivision` + `Cast`), prozedurale Texturen (*Voronoi*, *Gabor Texture*), `Mix Shader`. | [Handbuch](guides/05a_2026-11-03_Shading-Principled-BSDF-Texturen/README.md) · [Transkript](guides/05a_2026-11-03_Shading-Principled-BSDF-Texturen/transcript.txt) |
| **Teil 5b** | 03.11.2026 | `00:35:14` | **Glass/Metallic BSDF, Fresnel & Echtes Displacement:** `Glass BSDF` (*Multiscatter GGX*), `Metallic BSDF` (*F82 Tint*), Maskenkanten mit `RGB Curves` & `RGB to BW`, Klarlack-Schicht (*Mix* vs. *Add Shader*), blickwinkelabhängige Glasfärbung (`Fresnel`), echtes `Displacement Only` + `Vector Displacement` & `Subdivision` Level `8`. | [Handbuch](guides/05b_2026-11-03_Glass-Metallic-BSDF-Fresnel-Displacement/README.md) · [Transkript](guides/05b_2026-11-03_Glass-Metallic-BSDF-Fresnel-Displacement/transcript.txt) |
| **Teil 6a** | 10.11.2026 | `01:48:12` | **Displacement-Fix, Gabor-Löcher, Normal Map & Patina:** `Displacement`-Node (`Object Space`, `Scale = 0.0003`), Debug mit `Diffuse BSDF` & Node-Mute (`M`), `Gabor Texture` (`Value`-Ausgang) für organische Metall-Löcher, `Normal Map` (`OpenGL`) + `Noise Texture` (`Multifractal`), Patina-Roughness, `Mix Color` & Shader-Referenz. | [Handbuch](guides/06a_2026-11-10_Displacement-Fix-Gabor-Normal-Map-Patina/README.md) · [Transkript](guides/06a_2026-11-10_Displacement-Fix-Gabor-Normal-Map-Patina/transcript.txt) |
| **Teil 6b** | 10.11.2026 | `01:11:29` | **Volume-Shader, UV-Editing & Texture Paint:** Feinschliff an `Mix`/`RGB Curves`, `Principled Volume` + `Point Light` (`0,005 W`) und volumetrischer Nebel-Sphere, `4 cm`-Testwürfel mit `1024×1024`-Textur (`image-texture.png`), UV-Bemalung für *Base Color*, *Roughness* (*Airbrush*) & *IOR*, `Node Arrange` & Shader-Referenz. | [Handbuch](guides/06b_2026-11-10_Volume-Shader-UV-Editing-Texture-Paint/README.md) · [Transkript](guides/06b_2026-11-10_Volume-Shader-UV-Editing-Texture-Paint/transcript.txt) |
| **Teil 7** | 17.11.2026 | `02:55:51` | **Externe PBR-Texturen, Studio-Licht, Kamera & Rendering:** Poly Haven (`slate_driveway`, EXR, `Non-Color`, ARM-Maps via `Separate Color`, Moos & Nässe), 4 Lichtarten & 3-Punkt-Licht mit Hohlkehle, Kamera (`Camera to View`, *Shift*, *DoF*/*F-Stop*), World-HDRI & *Shadow Catcher*, **EEVEE vs. Cycles** & finaler Export. | [Handbuch](guides/07_2026-11-17_PBR-Maps-Studio-Licht-Kamera-Rendering/README.md) · [Transkript](guides/07_2026-11-17_PBR-Maps-Studio-Licht-Kamera-Rendering/transcript.txt) |

---

## Ordnerstruktur

```text
.
├── README.md                          # Diese Kursübersicht
├── .gitignore                         # Schließt .venv/, *.mp4 und audio.wav aus Git aus
├── scripts/                           # Lokale Transkriptions- und Screenshot-Pipeline
│   ├── batch_transcribe.py            # Batch-Transkription aller neuen .mp4-Videos auf GPU
│   ├── extract_and_transcribe.py      # Einzelvideo-Transkription mit faster-whisper (CUDA)
│   └── extract_screenshots.py         # Screenshot-Extraktion per JSON-Plan (ffmpeg)
└── guides/                            # Alle 11 Kursteile nach Nummer, Datum & Thema sortiert
    ├── 01_2026-10-06_Grundlagen-Lochstrebe-Mirror-Bevel/
    │   ├── README.md                  # Schritt-für-Schritt-Handbuch
    │   ├── transcript.txt             # Lesbares Transkript mit Zeitstempeln ([HH:MM:SS])
    │   ├── transcript.json / metadata.json / screenshots_plan.json
    │   └── screenshots/               # Alle eingebetteten Screenshots (.jpg / .png)
    ├── 02a_2026-10-13_Erstes-Loch-Snapping-Normals/
    ├── 02b_2026-10-13_Subdivision-Surface-Normals-Boolean/
    ├── 03a_2026-10-20_Geometry-Nodes-Einstieg-Halbring/
    ├── 03b_2026-10-20_Geometry-Nodes-Node-Groups-Array-Bevel/
    ├── 04_2026-10-27_Geometry-Nodes-Fix-SDF-Curves-Sculpting/
    ├── 05a_2026-11-03_Shading-Principled-BSDF-Texturen/
    ├── 05b_2026-11-03_Glass-Metallic-BSDF-Fresnel-Displacement/
    ├── 06a_2026-11-10_Displacement-Fix-Gabor-Normal-Map-Patina/
    ├── 06b_2026-11-10_Volume-Shader-UV-Editing-Texture-Paint/
    └── 07_2026-11-17_PBR-Maps-Studio-Licht-Kamera-Rendering/
```

---

## Lokale Pipeline für weitere Aufnahmen

1. **Audio extrahieren & transkribieren (GPU-Batch):**
   ```powershell
   D:\BlenderVids\.venv\Scripts\python.exe D:\BlenderVids\scripts\batch_transcribe.py
   ```
   *(Oder gezielt für ein Einzelvideo mit `extract_and_transcribe.py --video "<pfad.mp4>" --out-dir "D:\BlenderVids\guides\<ordner>"`.)*
2. **Screenshots extrahieren:**
   ```powershell
   D:\BlenderVids\.venv\Scripts\python.exe `
     D:\BlenderVids\scripts\extract_screenshots.py `
     --video "D:\BlenderVids\<DATEINAME>.mp4" `
     --plan "D:\BlenderVids\guides\<ORDNERNAME>\screenshots_plan.json" `
     --out-dir "D:\BlenderVids\guides\<ORDNERNAME>"
   ```
3. **Handbuch erstellen:** Anhand von `transcript.txt` und `screenshots/` wird die `README.md` im jeweiligen Ordner ergänzt und in dieser Haupt-`README.md` verlinkt.

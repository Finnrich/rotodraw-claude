# Rotodraw – 3D-Druck-Scheiben

Rotodraw-Schablonenscheiben (155 mm) für den Druck auf einem Bambu Lab P2S, erzeugt aus Affinity-SVGs (Scheibenebene + Zahlenebene).

## Dateien in `Rotodraw/`
| Datei | Inhalt |
|---|---|
| `rotodraw_hannes_ver2_taeler_155mm.stl` | Hannes ver2, Schlitze ca. 2 mm, Täler (Boden 1,0 mm, 1,4 mm breit) um alle schmalen Schlitze und Spitzen, Mittelloch 1,76 mm aus der SVG |
| `rotodraw_mumin_taeler_155mm.stl` | Mumin, enge Schlitze, mit gestuften Tälern (Boden 1,0 mm) um Schlitze < 1,4 mm |
| `rotodraw_M_ver2_155mm.stl` | Mumin ver2, breitere Schlitze (≥ 1,3 mm), ohne Täler |
| `rotodraw_mumin_155mm.stl` | Mumin, enge Schlitze, ohne Täler, 1,5-mm-Nadelloch |
| `rotodraw_scheibe_155mm.stl`, `rotodraw_scheibe.stl` | erste Scheibe (155 / 180 mm) |
| `scheibe1_repariert.stl` | reparierte Blender-Version der ersten Scheibe |

Alle: 2,0 mm Scheibe + 0,6 mm Zahlen (Zahlen 1,9–2,6 mm, in Bambu Farbwechsel bei 2,2 mm), ein Körper, wasserdicht geprüft.

## Bambu-Einstellungen (bewährt)
0,20 mm High Quality, Wandgenerator Arachne, 100 % geradlinige Füllung, X-Y-Loch-Kompensation 0,05 mm, Textured PEI.

## Skripte (`scripts/`)
Python mit svgelements, shapely 2.x, trimesh, manifold3d, numpy; Vorschauen mit OpenSCAD.
- `v2.py <scratch> <scheibe.svg> <zahlen.svg> <out.stl>` – baut Scheibe ohne Täler, prüft Netz, Schlitzbreiten, Stege, simuliert die Zeichnung.
- `v3.py … <out.stl> <Schwelle 1.4> <Boden 1.0> <flach 0.4>` – wie v2, plus Täler.
- `v4.py …` – wie v3, aber ohne Mumin-spezifische Teile (für beliebige SVG-Paare). Hannes ver2: Schwelle 2.6, Boden 1.0, flach 0.4.
- `g17.txt` – Glyphen-Umriss für die zwei SVG-`<text>`-Elemente „17“ (Arial Rounded MT Bold, erzeugt mit `glyph.ps1`).
- `sim.py` – Zuordnung Loch → Schritt für die Mumin-Zahlenebene (Positionen von Hand).

SVG-Quellen in `svg/`: bisher nur Hannes ver2 (Scheiben- und Zahlenebene). Neu bauen:
`python3 scripts/v4.py <ordner-mit-g17.txt> "svg/Rotodraw Hannes ver2 Scheibe.svg" "svg/Rotodraw Hannes ver2 Zahlen.svg" out.stl 2.6 1.0 0.4`
Die SVGs von Mumin, M ver2 und der ersten Hannes-Scheibe fehlen noch.

# Manish Pagar, Kalali (Vadodara): 20 × 625 Wp rooftop solar, 3D model and views

Version: **3D v1.0 (2026-11-30)**, NRG Technologists. Built from the approved **2D layout v1.2 (625 Wp × 20)**.

Only the house look is taken from `../architect-residence` (plaster, stone feature wall, glass, timber louvres, box window).
The surroundings are plain: a ground plane, a paved apron and a few simple trees. The trees stand well away from the panels and are lower than about 6.5 m, so they can't shade a roof at about 10 m. There is no video: stills only.

## Files

| File | What it is |
|---|---|
| `output/Manish Pagar - 3D v1.0.html` | Interactive 3D model in one file that works offline. View buttons are included, and **Structure on/off** shows or hides the GI frames. |
| `output/stills/Manish Pagar - 3D v1.0 - NN <view>.png` | 8 stills (1920×1080): 01 aerial south-east, 02 aerial south-west, 03 aerial north-west, 04 top view, 05 close-up, 06 structure, 07 south elevation, 08 approach |
| `Manish Pagar - 3D v1.0 - overview.png` | All 8 stills on one sheet |
| `src/Manish Pagar - layout v1.2.json` | The approved layout: terrace outline, tank box, 20 panels, 13 legs. build.mjs inlines it, so edit the design here. |

## Design (from the JSON)

- Front (south) row 7, back row 10, north row 3: 20 × 625 Wp (2382 × 1134 mm, portrait) = 12.50 kWp, about 18,100 units a year.
- Tilt is 10° facing south. The lowest edge is 3.5 ft (1.07 m) above the terrace floor. The north row continues the same plane, and the top of the north row is about 2.31 m.
- Raised GI tables with one column under each panel row. Frames (a rafter plus its columns) stand at the 13 leg positions in the JSON and are at most 2.8 m apart. The north row has its own frames. Purlins run under the top and bottom edge of every row, and every column has a base plate.
- The viewer checks the layout before rendering: 20 panels as 7/10/3, and 13 legs with every base plate inside the parapet. No leg stands on the tank, and frames are at most 2.8 m apart. render.mjs stops if any check fails.

## Assumptions to verify

1. **Terrace slab at about 10.05 m**: G+2 with a 0.45 m plinth and 3.2 m floor to floor. The parapet is 3 ft high and 230 mm thick, inside the outline.
2. **The terrace outline is the house footprint on every floor** (sizes from Google satellite).
3. **The water tank sits on a stone-clad stair/utility tower** in the SW cut-out, outside the terrace, rising from the ground. The tower is 0.95 m above the terrace, with an RCC tank on it whose top is 7 ft (2.13 m) above the terrace. A steel ladder runs from the terrace to the tank top.
4. **The facade is representative**, not the actual house. The entrance is on the south (timber door, stone panel and canopy), with a glass wall on the ground floor, a box window on the first floor and timber louvres on the second floor. There is no gate or compound wall (owner: only the house should look elegant). View 08 is an eye-level approach from the south.
5. **The panels are hardly visible from the street at eye level**, because the low 10° tables sit behind the 3 ft parapet. This is shown as it is.

## Rebuild

```bash
cd 3d-design/manish-pagar
node build.mjs                      # -> output/Manish Pagar - 3D v1.0.html
node render.mjs                     # -> output/stills (8 stills, swiftshader)
/tmp/wvenv/bin/python overview.py   # -> Manish Pagar - 3D v1.0 - overview.png
```

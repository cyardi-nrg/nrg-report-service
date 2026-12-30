<!-- README v1.1 (2026-12-07): v1.1 = layout data v1.6 — rafters 2.5–3 m apart (north terrace 4 rafters x 3 legs, south terrace and cabin top 3 x 2), no cross bracing. v1.0 files kept. -->
<!-- Version: v1.0 (2026-12-07) — README for the Satyen Gandhi residence 3D model (46 x 625 Wp = 28.75 kWp), NRG Technologists. -->
# Satyen Gandhi residence, Vadodara: 46 × 625 Wp rooftop solar, 3D model and views

Version: **3D v1.0 (2026-12-07)**, NRG Technologists. Built from the approved **2D layout v1.5 (625 Wp × 46)**.
Framework copied from `../manish-pagar` (viewer, build, render, overview v1.0). Only its house look is reused
(plaster, stone feature tower, glass, timber louvres, box window). The surroundings are plain: a ground plane, a paved apron,
a path to the entrance and a few simple trees (at most about 6.5 m tall, at least about 7 m from the house). No video: stills only.

## Files

| File | What it is |
|---|---|
| `output/Satyen Gandhi - 3D v1.0.html` | Interactive 3D model in one file that works offline. It has view buttons and a **Structure on/off** button that shows or hides the GI frames. |
| `output/stills/Satyen Gandhi - 3D v1.0 - NN <view>.png` | 9 stills (1920×1080): 01 aerial south-east, 02 aerial south-west, 03 aerial north-west, 04 top view (north up), 05 cabin top close-up, 06 north terrace close-up, 07 structure under the north terrace panels, 08 south terrace panels, 09 approach from the south |
| `Satyen Gandhi - 3D v1.0 - overview.png` | All 9 stills on one sheet |
| `src/Satyen Gandhi - layout v1.5.json` | The approved layout, an exact copy of the 2D v1.5 data: areas, doors, obstacles, 46 panels and 29 legs. build.mjs inlines it, so edit the design here. |
| `src/viewer.template.html` | The viewer: site data, house, tables, layout check, overlay and views |

## Design (from the JSON)

- **Data frame:** +X = north, +Y = east (as in the architect's plan, south on the left). In three.js, x = east and z = south.
  The mapping is `W(X, Y, h) = (Y − CY, h, −(X − CX))`.
- 46 × Waree 625 Wp (2382 × 1134 mm, portrait) = **28.75 kWp**, about **41,700 units a year** (kWp × 1450). All panels tilt 10° to the south.

| Table | Panels | Stands on | Lowest edge | Top edge | Legs |
|---|---|---|---|---|---|
| South terrace | 2 rows × 5 = 10 | terrace floor | 1.0 m | about 1.87 m | 6 (3 frames) |
| Cabin top | 2 rows × 6 = 12 | cabin roof (10 ft above the terrace) | 0.4 m | about 1.27 m | 8 (4 frames) |
| North terrace | 3 rows × 8 = 24 | terrace floor, up to the north parapet | 2.0 m | about 3.28 m | 15 (5 frames) |

- **Structure:** raised GI tables with one column under each panel row. The frames (a rafter down the slope plus its columns) stand at exactly the leg positions in the JSON and are at most 2.8 m apart. Purlins run under the top and bottom edge of every row, and every column has a base plate.
  - The tall north table has knee braces, X-bracing between the columns of every frame, X-bracing in the two end bays of every column line, and a tie along each column line.
  - The cabin-top table has short columns on the cabin roof.
- **Layout check:** the viewer checks the layout before rendering, and render.mjs stops if any check fails. It checks:
  - 46 panels in tables of 10 / 12 / 24, with rows 5/5, 6/6 and 8/8/8, and lowest edges of 1.0 / 0.4 / 2.0 m;
  - all 46 panels face south (the low end is the south end);
  - every frame has one column under each row;
  - every base plate is inside its terrace or on the cabin roof;
  - no leg stands on the water tank, the pumps / heat-pump zone, a skylight or a rainwater outlet;
  - frames are at most 2.8 m apart.

## Assumptions to verify

1. **Terrace floor at 9.42 m** above ground (architect: TERRACE LVL +30'-11"). The house is G+1 with a 0.6 m plinth, which gives about 4.4 m floor to floor.
2. **Parapets** are 3 ft (0.914 m) high and 230 mm thick, outside the inner faces given in the JSON. The north terrace has a 3 ft glass railing on a 150 mm upstand along its east edge, and along its north edge from y = 10.49 m to the east end.
3. **Staircase cabin + lift lobby** is one 10 ft box: `cabin_roof` + `lobby_extension`. The cabin roof slab runs to x = 0.125 m, as in the JSON. The `mumty_projection` is a 0.13 m RCC canopy at cabin-roof height over a small pocket at terrace level, beside the lobby. The stair tower's west face is clad in stone and has a tall stair window.
4. **Services court** (`services_area_lower`) is modelled as a slab 1.0 m below the terrace floor, with a few AC outdoor units on it and no panels. The real level is not on the plan.
5. **Obstacles:**
   - The pumps / heat-pump zone sits on a low concrete pad. The heat pump, two pumps and the GI pipes are representative.
   - The Sintex tank (Ø1.37 m, 1.32 m high) stands at the given centre.
   - The two skylights are glazed boxes 0.45 m high.
   - The rainwater outlets are floor gratings.
6. **The house below is representative**, not the actual facade. The footprint is the outer line of all the terrace areas: a narrow south wing under the south terrace, and the full width further north. The entrance is on the south (stone feature wall, timber door, steps, cantilever canopy), with a glass wall on the ground floor, a box window on the first floor, timber louvres on the east faces and a stone fin where the east face steps.
7. A steel cat ladder on the cabin's north face reaches the cabin roof. It is not in the plan; it is assumed for access.

## Rebuild

```bash
cd 3d-design/satyen-gandhi
node build.mjs                      # -> output/Satyen Gandhi - 3D v1.0.html
node render.mjs                     # -> output/stills (9 stills, swiftshader; stops if the layout check fails)
/tmp/wvenv/bin/python overview.py   # -> Satyen Gandhi - 3D v1.0 - overview.png
```

<!-- Version: v1.0 (2026-12-27) — README for the Netafim Irrigation India Pvt Ltd 3D model (65 x 710 Wp = 46.15 kWp), NRG Technologists. -->
# Netafim Irrigation India Pvt Ltd: 65 × 710 Wp rooftop solar, 3D model and views

Version **3D v1.0 (2026-12-27)**, NRG Technologists. It is built from the approved **2D layout v1.2** (2 frame, 710 Wp only).
The owner's markup of 26-12-2026 set three things: 1 panel added to the HO middle table, the HO bottom row in one line, and 2 frame as final.
The framework is copied from `../satyen-gandhi` (viewer, build, render, overview v1.1). Stills only, no video.

## Files

| File | What it is |
|---|---|
| `mklayout.mjs` | Writes `src/Netafim - layout v1.2.json`, the approved table positions. Edit the design here. |
| `src/viewer.template.html` | The viewer: both buildings, tables, layout check, labels and views. |
| `build.mjs` / `render.mjs` | Build `output/Netafim - 3D v1.0.html` (works offline) and render the 9 stills at 1920×1080. render.mjs refuses to render if the layout check fails. |
| `overview.py` | `Netafim - 3D v1.0 - overview.png`: all 9 stills on one sheet. |
| `src/site/` | Owner sketches, satellite screenshot and owner markups used for the layout. |

## Design

**Panels:** 710 Wp, 2384 × 1303 mm, portrait, 10° facing each building's south. Lowest edge is 0.914 m (3 ft) above the terrace. Tables are 2 rows deep.

**Placement:** sizes and directions come from Google Maps (29.9 px/m).
- The HO building's north side points 17° east of true north.
- The Utilities building's north side points 17° west of true north.

| Building | Table | Panels | Rafters (legs) |
|---|---|---|---|
| HO | south | 8 + 6 | 5 (9) |
| HO | middle | 2 + 5 | 4 (6). About 2 m apart: the rows are only 2 and 5 panels long |
| HO | north | 8 + 8 | 5 (10) |
| Utilities | south | 7 + 7 | 4 (8) |
| Utilities | north | 7 + 7 | 4 (8) |

**Totals:** 37 + 28 = **65 × 710 Wp = 46.15 kWp**, about **66,900 units a year**.

**Structure:**
- one column under each panel row;
- rafters 2.5–3 m apart (HO middle table excepted);
- purlins under the top and bottom edge of each row;
- a base plate under every column;
- short knee braces only, no cross bracing.

**Layout check before rendering:**
- 65 panels: 37 on HO, 28 on Utilities;
- all panels inside the parapet and facing south;
- 41 legs, every one inside the parapet;
- no leg on the DG enclosure, an AC unit, a VRV, a tank or an RCC stub.

**Assumed:**
- roof heights: HO 7.4 m (G+1), Utilities 4.6 m;
- building look and the neighbouring shed's roof (only its eave wall, 3.1 m above the Utilities terrace, comes from the site visit).

**Open on site:**
- stub height (taken as 0.95 m);
- AC / VRV / tank positions.

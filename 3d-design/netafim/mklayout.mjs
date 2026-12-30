// Version: v1.2.1 (2026-12-27; v1.2.1: shed gable data for 3D v1.1, panels unchanged) — writes "src/Netafim - layout v1.2.json": the approved 2D layout v1.2 for Netafim Irrigation India
// Pvt Ltd (2 frame, 710 Wp only: HO building 37 + Utilities building 28 = 65 panels = 46.15 kWp), for the 3D viewer.
// Sizes and south from Google Maps (29.9 px per m), equipment from the site photos, owner markups of 26-12-2026.
// Building frame: x = m across (east side), y = m along (north side), origin = SW outer corner of the building.
// bearing_deg = direction of the building's +y from true north. origin_px = SW outer corner in the satellite screenshot.
//   node mklayout.mjs
import { writeFileSync } from 'node:fs';
const P = { w: 1.303, l: 2.384, t: 0.035, wp: 710, tilt_deg: 10 }, GAP = 0.02, p = P.w + GAP;
const run = (x0, n) => Array.from({ length: n }, (_, k) => +(x0 + k * p).toFixed(3));
const HO = {
  key: 'HO', name: 'HO building', bearing_deg: 17, origin_px: [655, 690], roof_m: 7.4, parapet_m: 0.89, wall_m: 0.23,
  outer: [[0,0],[12.2,0],[12.2,3.5],[8.0,7.4],[8.0,10.2],[12.2,12.5],[12.2,22.4],[0,22.4],[0,14.3],[3.7,14.3],[3.7,7.4],[0,7.4]],
  porch: [[8.0,7.4],[12.2,3.5],[12.2,12.5],[8.0,10.2]],                  // lower roof east of the waist (3.6 m)
  dg: { box: [0, 7.4, 3.7, 14.3], top_above_terrace_m: 2.6 },             // DG / services enclosure in the west notch
  // AC outdoor units on pads (keep-outs): [x0, y0, x1, y1, height]
  ac_units: [[0.6,21.35,1.5,21.9,0.9],[1.9,21.35,3.3,21.9,1.0],[3.7,21.35,4.6,21.9,0.9],[5.0,21.35,5.9,21.9,0.9],
             [6.6,21.35,7.5,21.9,0.9],[8.2,21.35,9.6,21.9,1.0],[10.2,21.35,11.1,21.9,0.9],
             [0.5,6.6,1.4,7.1,0.8],[2.0,6.6,2.9,7.1,0.8],[8.3,8.0,8.8,8.9,0.8],[8.3,9.2,8.8,10.0,0.8]],
  ac_diag: [[11.1,4.0],[10.0,5.0],[8.9,6.0]],                              // units along the inside of the south waist wall
  tables: [
    { name: 'HO south',  low_y: 1.03,  rows: [run(0.53, 8), run(0.53, 6)],   rafters: [0.73, 3.237, 5.743, 8.25, 10.79] },
    { name: 'HO middle', low_y: 10.53, rows: [run(4.83, 2), run(4.83, 5)],   rafters: [5.13, 7.16, 9.14, 11.12],
      spacing_exception: 'rows of 2 and 5 panels: rafters about 2 m apart' },
    { name: 'HO north',  low_y: 16.28, rows: [run(1.081, 8), run(1.081, 8)], rafters: [1.331, 3.847, 6.363, 8.879, 11.395] },
  ],
};
const stubs = [];
for (const y of [0.8, 5.5, 10.2, 14.9]) for (const x of [2.8, 6.4, 11.2]) {
  const big = x === 6.4 && (y === 5.5 || y === 10.2);
  stubs.push([+(x - (big ? 0.5 : 0.25)).toFixed(2), +(y - 0.3).toFixed(2), +(x + (big ? 0.5 : 0.25)).toFixed(2), +(y + 0.3).toFixed(2)]);
}
const UT = {
  key: 'UT', name: 'Utilities building', bearing_deg: -17, origin_px: [245, 1335], roof_m: 4.6, parapet_m: 0.74, wall_m: 0.23,
  outer: [[0,0],[12.0,0],[12.0,15.6],[0,15.6]],
  stubs, stub_h: 0.95,
  // neighbouring shed (3D v1.1, owner markup 27-12-2026): its gable end is the wall on the west edge (x = 0); ridge runs west at y = ridge_y
  shed: { y0: -1.0, y1: 16.6, ridge_y: 7.8, ridge_above_terrace_m: 3.1, eave_above_terrace_m: 1.0, length_m: 16 },
  ac_strip: [0.23, 0.6, 1.2, 15.0],                                        // AC frames / units along the shed wall
  vrv: [[8.3,0.35,9.6,1.25],[9.8,0.35,11.1,1.25]], vrv_h: 1.8,
  tanks: [{ c: [7.1, 1.1], d: 1.5, h: 1.6, colour: 'black' }, { c: [2.0, 1.2], d: 1.2, h: 1.8, colour: 'white' }],
  tables: [
    { name: 'Utilities south', low_y: 3.13, rows: [run(2.2, 7), run(2.2, 7)], rafters: [2.35, 5.3, 8.2, 10.7] },
    { name: 'Utilities north', low_y: 8.88, rows: [run(2.2, 7), run(2.2, 7)], rafters: [2.35, 5.3, 8.2, 10.7] },
  ],
};
const L = { version: 'v1.2', project: 'Netafim Irrigation India Pvt Ltd', px_per_m: 29.9, low_edge_m: 0.914, gap_m: GAP,
  row_step_m: +(P.l * Math.cos(P.tilt_deg * Math.PI / 180) + GAP).toFixed(4), panel: P,
  expect: { panels: 65, HO: 37, UT: 28, legs: 41 }, buildings: [HO, UT] };
writeFileSync('src/Netafim - layout v1.2.json', JSON.stringify(L, null, 1));
console.log('panels', [HO, UT].map(b => b.tables.reduce((s, t) => s + t.rows.flat().length, 0)), 'row step', L.row_step_m);

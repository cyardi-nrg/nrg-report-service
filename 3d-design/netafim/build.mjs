// Version: v1.1 (2026-12-27; v1.1: shed gable fixed) — builds the single-file 3D viewer for Netafim Irrigation India Pvt Ltd
// (HO building 37 + Utilities building 28 = 65 x 710 Wp = 46.15 kWp). Framework copied from ../satyen-gandhi (build.mjs v1.1).
// Inlines three.js r158 (MIT) and the NRG logo (both shared with ../jain-granite/src) and the approved layout
// ("src/Netafim - layout v1.2.json", written by mklayout.mjs) into src/viewer.template.html so the output opens offline.
//   node mklayout.mjs && node build.mjs      -> "output/Netafim - 3D v1.1.html"
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

export const VERSION = 'v1.1';
const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, 'output');
mkdirSync(out, { recursive: true });

const tpl = readFileSync(join(here, 'src/viewer.template.html'), 'utf8');
const three = readFileSync(join(here, '../jain-granite/src/vendor/three-r158.min.js'), 'utf8')
  .replace(/^console\.warn\([^)]*\)/, '0');   // silence the "build/three.min.js is deprecated" console banner
const logo = 'data:image/png;base64,' + readFileSync(join(here, '../jain-granite/src/assets/nrg-logo.png')).toString('base64');
const layout = JSON.stringify(JSON.parse(readFileSync(join(here, 'src/Netafim - layout v1.2.json'), 'utf8')));

for (const ph of ['/*__THREE__*/', '/*__LOGO__*/', '/*__LAYOUT__*/']) {
  if (!tpl.includes(ph)) throw new Error(`${ph} placeholder missing from template`);
}
const html = tpl.replace('/*__LOGO__*/', () => logo).replace('/*__LAYOUT__*/', () => layout).replace('/*__THREE__*/', () => three);
const file = join(out, `Netafim - 3D ${VERSION}.html`);
writeFileSync(file, html);
console.log(`wrote ${file} (${(html.length / 1024).toFixed(0)} KB)`);

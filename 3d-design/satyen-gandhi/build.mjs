// Version: v1.1 (2026-12-07; v1.1: layout v1.6 - rafters 2.5-3 m, no cross bracing) — builds the single-file 3D viewer for the Satyen Gandhi residence, Vadodara
// (46 x 625 Wp = 28.75 kWp). Framework copied from ../manish-pagar (build.mjs v1.0).
// Inlines three.js r158 (MIT) and the NRG logo (both shared with ../jain-granite/src) and the approved layout
// ("src/Satyen Gandhi - layout v1.6.json") into src/viewer.template.html so the output opens offline.
//   node build.mjs            -> "output/Satyen Gandhi - 3D v1.1.html"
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
const layout = JSON.stringify(JSON.parse(readFileSync(join(here, 'src/Satyen Gandhi - layout v1.6.json'), 'utf8')));

for (const ph of ['/*__THREE__*/', '/*__LOGO__*/', '/*__LAYOUT__*/']) {
  if (!tpl.includes(ph)) throw new Error(`${ph} placeholder missing from template`);
}
const html = tpl.replace('/*__LOGO__*/', () => logo).replace('/*__LAYOUT__*/', () => layout).replace('/*__THREE__*/', () => three);
const file = join(out, `Satyen Gandhi - 3D ${VERSION}.html`);
writeFileSync(file, html);
console.log(`wrote ${file} (${(html.length / 1024).toFixed(0)} KB)`);

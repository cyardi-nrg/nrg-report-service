// Parklane Solitaire - renders the 3D stills (render.mjs v1.0, 2026-12-27) from the built viewers, 1920x1080, headless Chromium.
//   node render.mjs [625|710] [--only top,roof]  -> output/stills/"Parklane Solitaire - 3D v1.0 - <kind> Wp - NN <view>.png"
import { mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
let playwright; try { playwright = require('playwright'); } catch { playwright = require('/opt/node22/lib/node_modules/playwright'); }
const VER = 'v1.0', here = dirname(fileURLToPath(import.meta.url)), out = join(here, 'output');
mkdirSync(join(out, 'stills'), { recursive: true });
const args = process.argv.slice(2), kinds = args.filter(a => /^\d+$/.test(a)), oi = args.indexOf('--only');
const only = oi >= 0 ? args[oi + 1].split(',') : null;
const NAMES = { aerial_se: 'aerial from the south-east', aerial_sw: 'aerial from the south-west', top: 'top view', south: 'from the south',
                close: 'close-up of the panels', roof: 'roof from the north-east', structure: 'structure under the panels' };
const launch = { args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] };
const browser = await playwright.chromium.launch(launch);
for (const k of (kinds.length ? kinds : ['625', '710'])) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await page.goto(pathToFileURL(join(out, `Parklane Solitaire - 3D ${VER} - ${k} Wp.html`)).href + '?capture=1');
  await page.waitForFunction(() => window.__nrg3d, null, { timeout: 180000 });
  const views = await page.evaluate(() => window.__nrg3d.views);
  for (const [i, v] of views.entries()) {
    if (only && !only.includes(v)) continue;
    await page.evaluate(v => window.__nrg3d.view(v), v);
    await page.waitForTimeout(300);
    const f = join(out, 'stills', `Parklane Solitaire - 3D ${VER} - ${k} Wp - ${String(i + 1).padStart(2, '0')} ${NAMES[v] || v}.png`);
    await page.screenshot({ path: f }); console.log(f);
  }
  await page.close();
}
await browser.close();
